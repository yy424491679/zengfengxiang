"""验证中文 CSV 表头、流式数据、失败保护及并发追加。"""

import codecs
import os
import tempfile
import unittest
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import closing
from multiprocessing import get_context
from pathlib import Path
from unittest.mock import patch

from zfx import CSV


def _追加编号(参数):
    文件, 编号 = 参数
    return CSV.追加一行(文件, {"编号": str(编号), "姓名": "甲"})


class 表格测试(unittest.TestCase):
    def setUp(self):
        临时 = tempfile.TemporaryDirectory()
        self.addCleanup(临时.cleanup)
        self.根 = Path(临时.name)
        self.源 = self.根 / "源.csv"
        self.目标 = self.根 / "目标.csv"

    def 填写(self, 文本):
        self.源.write_bytes(文本.encode("utf-8"))

    def test_BOM与文本往返(self):
        行 = [{"编号": "001", "备注": '前,后\r\n"引用"', "数量": 0},
             {"数量": None, "备注": "", "编号": "002"}]
        self.assertEqual(CSV.写入文件(self.源, 行), 2)
        self.assertTrue(self.源.read_bytes().startswith(codecs.BOM_UTF8))
        self.assertEqual(CSV.读取表头(self.源), ["编号", "备注", "数量"])
        self.assertEqual(CSV.读取为列表(self.源), [["001", '前,后\r\n"引用"', "0"], ["002", "", ""]])
        self.assertEqual(CSV.读取为字典列表(self.源)[0]["备注"], '前,后\r\n"引用"')
        self.assertEqual(CSV.读取指定列(self.源, "编号"), ["001", "002"])
        self.assertEqual(CSV.统计数据行数(self.源), 2)
        self.assertTrue(CSV.检查文件(self.源)["有效"])

    def test_空行与引号内空值(self):
        self.填写('\n名字\r\n\n""\r\n  \r\n')
        self.assertEqual(CSV.读取为列表(self.源), [[""], ["  "]])

    def test_空文件及仅表头(self):
        for 内容, 列 in [("", []), ("A,B", ["A", "B"])]:
            self.填写(内容)
            self.assertEqual(CSV.读取表头(self.源), 列)
            self.assertEqual(CSV.读取为字典列表(self.源), [])
            self.assertEqual(CSV.统计数据行数(self.源), 0)
            self.assertEqual(list(CSV.分批读取(self.源, 2)), [])

    def test_制表符和无表头(self):
        self.填写("0001\t甲\n0002\t乙\n")
        选项 = {"有表头": False, "分隔符": "\t"}
        self.assertEqual(CSV.读取指定列(self.源, 0, **选项), ["0001", "0002"])
        self.assertEqual(list(CSV.逐行读取(self.源, **选项)), [["0001", "甲"], ["0002", "乙"]])
        self.assertEqual(CSV.统计数据行数(self.源, **选项), 2)
        with self.assertRaises(ValueError):
            CSV.读取指定列(self.源, "编号", **选项)

    def test_读取列错误(self):
        self.填写("甲,乙\n1,2")
        for 列 in [2, -1, "丙"]:
            with self.assertRaises(ValueError):
                CSV.读取指定列(self.源, 列)
        with self.assertRaises(TypeError):
            CSV.读取指定列(self.源, True)

    def test_表头错误含实际行号(self):
        for 标题 in ["甲,甲", "甲,,乙"]:
            self.填写("\n" + 标题 + "\n")
            with self.assertRaisesRegex(ValueError, "第 2 行"):
                CSV.读取表头(self.源)
            self.assertEqual(CSV.检查文件(self.源)["问题"][0]["行号"], 2)

    def test_逐行读取途中报告实际行号(self):
        self.填写('名字,备注\n甲,"第一行\n第二行"\n乙\n')
        with closing(CSV.逐行读取(self.源)) as 流:
            self.assertEqual(next(流)["备注"], "第一行\n第二行")
            with self.assertRaisesRegex(ValueError, "第 4 行"):
                next(流)
        self.源.unlink()

    def test_分批与提前退出释放文件(self):
        CSV.写入文件(self.源, ({"编号": i} for i in range(7)))
        with closing(CSV.分批读取(self.源, 3)) as 批:
            self.assertEqual(len(next(批)), 3)
        self.assertEqual([len(项) for 项 in CSV.分批读取(self.源, 3)], [3, 3, 1])
        self.源.unlink()

    def test_语法错误与汇总上限(self):
        self.填写('甲,乙\n1\n"2\n续行",3,4\n"意外结尾')
        报告 = CSV.检查文件(self.源, 最多问题数=2)
        self.assertFalse(报告["有效"])
        self.assertEqual(报告["数据行数"], 2)
        self.assertEqual(报告["问题数"], 3)
        self.assertEqual([问题["行号"] for 问题 in 报告["问题"]], [2, 3])
        with self.assertRaisesRegex(ValueError, "第 2 行"):
            CSV.统计数据行数(self.源)

    def test_正常和异常的输入参数(self):
        self.填写("甲\n1\n")
        for 量 in [False, 0, -2, 3.5]:
            with self.assertRaises(ValueError):
                list(CSV.分批读取(self.源, 量))
            with self.assertRaises(ValueError):
                CSV.按行数拆分文件(self.源, self.根 / "分片", 量)
        for 符号 in ['"', "\r", "\n", "", "ab"]:
            with self.assertRaises(ValueError):
                CSV.读取表头(self.源, 分隔符=符号)
        with self.assertRaises(FileNotFoundError):
            CSV.检查文件(self.目标)
        with self.assertRaises(UnicodeDecodeError):
            CSV.检查文件(self.源, 编码="ascii")

    def test_现有文件无结尾换行及字段乱序(self):
        for 尾 in [b"", b"\n", b"\r", b"\r\n"]:
            self.源.write_bytes(b"a,b\n0,1" + 尾)
            self.assertEqual(CSV.追加多行(self.源, [{"b": "x", "a": "02"}, {"a": "03", "b": "y"}]), 2)
            self.assertEqual(CSV.读取为列表(self.源), [["0", "1"], ["02", "x"], ["03", "y"]])
            self.assertNotIn(codecs.BOM_UTF8, self.源.read_bytes())

    def test_其他编码追加不重复写入BOM(self):
        for 编码 in ["utf-8-sig", "gb18030", "utf-16", "utf-32"]:
            self.源.write_bytes("编号,姓名\n001,甲".encode(编码))
            CSV.追加一行(self.源, {"姓名": "乙", "编号": "002"}, 编码=编码)
            self.assertEqual(CSV.读取指定列(self.源, 0, 编码=编码), ["001", "002"])
        self.源.write_bytes(codecs.BOM_UTF16_BE + "A,B\n1,2".encode("utf-16-be"))
        CSV.追加一行(self.源, {"A": 3, "B": 4}, 编码="utf-16")
        self.assertEqual(CSV.读取为列表(self.源, 编码="utf-16"), [["1", "2"], ["3", "4"]])

    def test_无数据表头与首建(self):
        self.assertEqual(CSV.追加多行(self.源, [], 表头=["甲", "乙"]), 0)
        self.assertEqual(CSV.读取表头(self.源), ["甲", "乙"])
        for 内容 in [b"", codecs.BOM_UTF8, b"\n\n"]:
            self.源.write_bytes(内容)
            CSV.追加一行(self.源, {"编号": "001"})
            self.assertEqual(CSV.读取为字典列表(self.源), [{"编号": "001"}])
        self.源.unlink()
        CSV.追加多行(self.源, [["甲", "乙"], ["丙", "丁"]])
        self.assertEqual(CSV.读取为列表(self.源, 有表头=False)[0], ["甲", "乙"])

    def test_字段或生成器失败保护原件(self):
        self.填写("a,b\n001,原值")
        原文 = self.源.read_bytes()

        def 意外中止():
            yield {"a": "甲", "b": 2}
            raise RuntimeError("输入中断")

        for 写 in [CSV.写入文件, CSV.追加多行]:
            with self.assertRaisesRegex(RuntimeError, "输入中断"):
                写(self.源, 意外中止())
            self.assertEqual(self.源.read_bytes(), 原文)
            with self.assertRaisesRegex(ValueError, "缺少.*b.*多出.*c"):
                写(self.源, [{"a": 1, "b": 2}, {"a": 3, "c": 4}])
            self.assertEqual(self.源.read_bytes(), 原文)
        with self.assertRaises(ValueError):
            CSV.追加多行(self.目标, [[1], [2, 3]])
        self.assertFalse(self.目标.exists())
        self.assertEqual(list(self.根.iterdir()), [self.源])

    def test_模拟提交阶段部分追加失败回滚(self):
        self.填写("a,b\n1,2")
        原文 = self.源.read_bytes()
        写入 = os.write
        已写 = []
        def 模拟磁盘不足(描述符, 数据):
            if 已写:
                raise OSError("磁盘已满")
            已写.append(写入(描述符, 数据[:1]))
            return 已写[-1]
        with patch("zfx.CSV._表格.os.write", side_effect=模拟磁盘不足):
            with self.assertRaisesRegex(OSError, "磁盘已满"):
                CSV.追加一行(self.源, ["甲", "乙"])
        self.assertEqual(self.源.read_bytes(), 原文)

    def test_合并列对齐与原地输出(self):
        self.填写("编号,昵称\n1,甲")
        次表 = self.根 / "次表.csv"
        次表.write_text("昵称,编号\n乙,2\n", encoding="utf-8")
        self.assertEqual(CSV.合并文件([self.源, 次表], self.源), 2)
        self.assertEqual(CSV.读取为列表(self.源), [["1", "甲"], ["2", "乙"]])
        旧内容 = self.源.read_bytes()
        次表.write_text("不同列,昵称\n3,丙\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "表头"):
            CSV.合并文件([self.源, 次表], self.源)
        self.assertEqual(self.源.read_bytes(), 旧内容)

    def test_筛选及业务回调异常保护(self):
        self.填写("甲,乙\n1,2\n3,4")
        self.assertEqual(CSV.筛选行到文件(self.源, self.目标, lambda 行: 行["甲"] == "3"), 1)
        以前 = self.目标.read_bytes()
        with self.assertRaises(ZeroDivisionError):
            CSV.筛选行到文件(self.源, self.目标, lambda 行: 1/0)
        self.assertEqual(self.目标.read_bytes(), 以前)
        self.assertEqual(CSV.筛选行到文件(self.源, self.源, lambda 行: False), 0)
        self.assertEqual(CSV.读取表头(self.源), ["甲", "乙"])

    def test_多列去重保持顺序(self):
        self.填写("a,b,c\n1,2,第一\n1,2,第二\n1,3,第三")
        self.assertEqual(CSV.按列去重到文件(self.源, self.目标, ["a", "b"]), 2)
        self.assertEqual(CSV.读取指定列(self.目标, "c"), ["第一", "第三"])
        self.assertEqual(CSV.按列去重到文件(self.源, self.源, "a"), 1)

    def test_分片跨行表头互不覆盖(self):
        self.填写('a,b\n1,"第一\n第二"\n2,三\n3,四')
        目录 = self.根 / "分片"
        路径 = CSV.按行数拆分文件(self.源, 目录, 2)
        self.assertEqual([p.name for p in 路径], ["000001.csv", "000002.csv"])
        self.assertEqual(CSV.读取指定列(路径[0], "b"), ["第一\n第二", "三"])
        self.assertEqual(CSV.读取为列表(路径[1]), [["3", "四"]])
        with self.assertRaises(FileExistsError):
            CSV.按行数拆分文件(self.源, 目录, 1)

    def test_坏分片不会发布任何结果(self):
        self.填写('a,b\n1,2\n1')
        with self.assertRaisesRegex(ValueError, "第 3 行"):
            CSV.按行数拆分文件(self.源, self.根 / "分片", 1)
        self.assertEqual(list(self.根.iterdir()), [self.源])

    def test_线程与进程同时首次追加(self):
        for 执行器 in [ThreadPoolExecutor(max_workers=3), ProcessPoolExecutor(max_workers=3, mp_context=get_context("spawn"))]:
            with 执行器:
                数量 = list(执行器.map(_追加编号, [(self.源, i) for i in range(30)]))
                self.assertEqual(sum(数量), 30)
            self.assertEqual(sorted(map(int, CSV.读取指定列(self.源, "编号"))), list(range(30)))
            self.源.unlink()
