"""文本文件升级的行为和失败恢复回归。全部用例使用独立临时目录。"""

import importlib
import os
import unittest
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from zfx import 文本文件


class 文本读写测试(unittest.TestCase):
    def setUp(self):
        临时 = TemporaryDirectory()
        self.addCleanup(临时.cleanup)
        self.目录 = Path(临时.name)
        self.文件 = self.目录 / "记录.txt"

    def 写入(self, 内容):
        self.文件.write_bytes(内容.encode("utf-8"))

    def 读取(self):
        return self.文件.read_text(encoding="utf-8")

    def test_所有覆盖入口在提交失败时保留原始字节(self):
        入口参数 = {
            "依次写出列表": (["新"],), "保存列表到文本": (["新"],),
            "清空文本文件": (), "重写内容": ("新",), "修改指定行内容": (1, "新"),
            "删除包含关键词的行": ("甲",), "删除指定行": (1,), "删除空行": (),
            "删除重复行并返回数量": (), "指定行插入内容": (1, "新"), "文本按行去重": (),
            "替换包含关键词的整行": ("甲", "新"), "替换指定内容": ("甲", "新"),
            "给每一行添加前缀": ("标记",), "给每一行追加后缀": ("标记",),
        }
        self.写入("甲\r\n\n甲")
        原始字节 = self.文件.read_bytes()
        for 名称, 参数 in 入口参数.items():
            with self.subTest(名称=名称), patch("os.replace", side_effect=PermissionError("模拟无法提交")) as 提交:
                结果 = getattr(文本文件, 名称)(self.文件, *参数)
                self.assertIs(结果, None if 名称 == "删除重复行并返回数量" else False)
                提交.assert_called_once()
                self.assertEqual(self.文件.read_bytes(), 原始字节)
                self.assertEqual(list(self.目录.iterdir()), [self.文件])

    def test_转换到一半失败和坏编码都不提交(self):
        self.写入("旧内容")
        self.assertFalse(文本文件.依次写出列表(self.文件, ["第一行", "\udfff"]))
        self.assertFalse(文本文件.重写内容(self.文件, 123))
        self.assertEqual(self.读取(), "旧内容")
        坏内容 = b"ok\n" * 10000 + b"\xff"
        self.文件.write_bytes(坏内容)
        self.assertFalse(文本文件.删除空行(self.文件))
        self.assertEqual(self.文件.read_bytes(), 坏内容)
        self.assertEqual(list(self.目录.iterdir()), [self.文件])

    def test_缺少文件和越界不创建或触及原件(self):
        self.assertFalse(文本文件.删除空行(self.文件))
        self.assertFalse(self.文件.exists())
        self.写入("甲\r\n乙")
        原始 = self.文件.read_bytes()
        with patch("os.replace") as 提交:
            self.assertFalse(文本文件.修改指定行内容(self.文件, 3, "丙"))
            self.assertFalse(文本文件.删除指定行(self.文件, 0))
            提交.assert_not_called()
        self.assertEqual(self.文件.read_bytes(), 原始)

    def test_过滤和前后缀保留原来的空行规则(self):
        self.写入("   \r\n\n 甲 \n错误 乙\n丙")
        self.assertTrue(文本文件.删除空行(self.文件))
        self.assertEqual(self.读取(), " 甲 \n错误 乙\n丙")
        self.assertTrue(文本文件.删除包含关键词的行(self.文件, "错误"))
        self.assertEqual(self.读取(), " 甲 \n丙")
        self.assertTrue(文本文件.给每一行添加前缀(self.文件, ">"))
        self.assertTrue(文本文件.给每一行追加后缀(self.文件, "!"))
        self.assertEqual(self.读取(), "> 甲 !\n>丙!\n")
        self.assertTrue(文本文件.替换包含关键词的整行(self.文件, "丙", "丁"))
        self.assertEqual(self.读取(), "> 甲 !\n丁\n")

    def test_两种去重接口的末行约定(self):
        输入 = "\n甲\n 甲\n甲 \n甲\n\n丙"
        self.写入(输入)
        self.assertEqual(文本文件.删除重复行并返回数量(self.文件), 2)
        self.assertEqual(self.读取(), "\n甲\n 甲\n甲 \n丙")
        self.写入(输入)
        self.assertTrue(文本文件.文本按行去重(self.文件))
        self.assertEqual(self.读取(), "\n甲\n 甲\n甲 \n丙\n")

    def test_内存和磁盘去重结果一致(self):
        行 = ["", "订单", " 订单", "订单 ", "😀", "a\0b", "a\0c", "订单", "", "😀"]
        输入 = "\n".join(行)
        for 名称 in ("文本按行去重", "删除重复行并返回数量"):
            输出 = []
            for 磁盘 in [False, True]:
                self.写入(输入)
                结果 = getattr(文本文件, 名称)(self.文件, 使用磁盘索引=磁盘)
                输出.append((结果, self.文件.read_bytes()))
                self.assertEqual(self.读取().splitlines(), list(dict.fromkeys(行)))
            self.assertEqual(输出[0], 输出[1])
        self.写入(输入)
        self.assertFalse(文本文件.文本按行去重(self.文件, 使用磁盘索引="是"))
        self.assertEqual(self.读取(), 输入)

    def test_磁盘索引处理失败时关闭并保留原文件(self):
        import sqlite3

        连接列表 = []

        class 失败连接(sqlite3.Connection):
            def execute(self, 查询, *args):
                if 查询.startswith("INSERT"):
                    raise sqlite3.OperationalError("模拟临时磁盘已满")
                return super().execute(查询, *args)

        def 新连接(名称):
            self.assertEqual(名称, "")
            连接 = 失败连接(名称)
            连接列表.append(连接)
            return 连接

        self.写入("甲\n甲")
        with patch.object(sqlite3, "connect", side_effect=新连接):
            self.assertIsNone(文本文件.删除重复行并返回数量(self.文件, 使用磁盘索引=True))
        self.assertEqual(self.读取(), "甲\n甲")
        self.assertEqual(list(self.目录.iterdir()), [self.文件])
        with self.assertRaises(sqlite3.ProgrammingError):
            连接列表[0].cursor()

    def test_大文件过滤逐行写入(self):
        import tracemalloc

        行组 = b"job-1234567890\n\n" * 4096
        with self.文件.open("wb") as 文件:
            for _ in range(48):
                文件.write(行组)
        总大小 = self.文件.stat().st_size
        # 独立开启时检查 Python 缓冲，避免对宿主已开启的内存跟踪产生干扰。
        检查峰值 = not tracemalloc.is_tracing()
        if 检查峰值:
            tracemalloc.start()
        try:
            self.assertTrue(文本文件.删除空行(self.文件))
            if 检查峰值:
                self.assertLess(tracemalloc.get_traced_memory()[1], 总大小 // 2)
        finally:
            if 检查峰值:
                tracemalloc.stop()
        self.assertEqual(文本文件.取行数(self.文件), 48 * 4096)

    def test_插入的越界和负数遵循原列表规则(self):
        for 原文 in ("甲\n乙\n丙", "", "甲\n"):
            for 行号 in (-20, -1, 0, 1, 2, 40):
                with self.subTest(原文=原文, 行号=行号):
                    self.写入(原文)
                    预期 = 原文.splitlines(keepends=True)
                    预期.insert(行号 - 1, "新\n")
                    self.assertTrue(文本文件.指定行插入内容(self.文件, 行号, "新"))
                    self.assertEqual(self.读取(), "".join(预期))

    def test_修改与删除行仅影响指定行(self):
        self.写入("甲\n乙\n丙")
        self.assertTrue(文本文件.修改指定行内容(self.文件, 2, " 新 "))
        self.assertTrue(文本文件.删除指定行(self.文件, 1))
        self.assertEqual(self.读取(), " 新 \n丙")

    def test_跨块替换与字符串内置结果相同(self):
        cases = [
            ("甲" * 65535 + "AB\nC" + "甲", "AB\nC", "替换"),
            ("1" * 65537 + "b", "111", "X"),
            ("Z" * 65537 + "Z" * 65537 + "end", "Z" * 65537, "."),
            ("a\r\nb", "\n", "|"), ("甲乙", "", "+"), ("", "", "#"),
            ("甲\n乙", "甲", ""), ("x" * 200000, "o", "X"), ("", "a", "X")
        ]
        for 原文, 旧, 新 in cases:
            with self.subTest(长度=len(原文), 旧长度=len(旧)):
                self.写入(原文)
                预期 = self.读取().replace(旧, 新)
                self.assertTrue(文本文件.替换指定内容(self.文件, 旧, 新))
                self.assertEqual(self.读取(), 预期)

    def test_分块查找并统计含换行的字符数(self):
        原文 = " " * 65535 + "甲\r\n乙" + " " * 65536
        self.写入(原文)
        self.assertTrue(文本文件.判断文本是否包含内容(self.文件, "甲\n乙"))
        self.assertFalse(文本文件.判断文本是否包含内容(self.文件, "甲乙"))
        self.assertFalse(文本文件.判断文本是否包含内容(self.文件, ""))
        self.assertEqual(文本文件.统计字符数(self.文件), len(self.读取()))

    def test_随机抽样包含空行(self):
        self.写入("甲\n\n乙")
        模块 = importlib.import_module("zfx.文本文件.读取随机一行")
        with patch.object(模块.random, "randrange", side_effect=[0, 0, 2]) as 随机:
            self.assertEqual(文本文件.读取随机一行(self.文件), "")
            self.assertEqual([参数.args[0] for 参数 in 随机.call_args_list], [1, 2, 3])
        self.写入("")
        self.assertIsNone(文本文件.读取随机一行(self.文件))

    def test_读取指定行的七种用法(self):
        self.写入("\n 甲,乙 \n末行")
        self.assertEqual(文本文件.取指定行内容(self.文件, 1), "")
        self.assertIsNone(文本文件.取指定行内容(self.文件, 4))
        self.assertIsNone(文本文件.取指定行内容(self.文件, 1.5))
        self.assertEqual(文本文件.取指定行内容_分割(self.文件, 2, ","), ["甲", "乙"])
        self.assertEqual(文本文件.取指定行内容_取左边(self.文件, 2, ","), " 甲")
        self.assertEqual(文本文件.取指定行内容_取右边(self.文件, 2, ","), "乙 ")
        self.assertEqual(文本文件.取指定行内容_取中间(self.文件, 2, "甲", "乙"), ",")
        self.assertEqual(文本文件.取指定行内容_取长度(self.文件, 3), 2)
        self.assertEqual(文本文件.取指定行内容_取出现次数(self.文件, 2, ","), 1)

    def test_逐行惰性读取原样换行与提前释放(self):
        临时流 = 文本文件.逐行读取(self.文件)
        with self.assertRaises(FileNotFoundError):
            next(临时流)
        self.写入(" 甲 \r\n乙\n\r丙")
        self.assertEqual(list(文本文件.逐行读取(self.文件)), [" 甲 ", "乙", "", "丙"])
        self.assertEqual(list(文本文件.逐行读取(self.文件, 保留换行=True)), [" 甲 \r\n", "乙\n", "\r", "丙"])
        with closing(文本文件.逐行读取(self.文件)) as 行流:
            self.assertEqual(next(行流), " 甲 ")
        os.remove(self.文件)
        self.文件.write_bytes("订单".encode("gbk"))
        self.assertEqual(list(文本文件.逐行读取(self.文件, 编码="gbk")), ["订单"])
        with self.assertRaises(UnicodeDecodeError):
            list(文本文件.逐行读取(self.文件))


if __name__ == "__main__":
    unittest.main()
