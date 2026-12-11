"""验证 INI 格式保留、类型读取、批量提交与新增默认值。"""

import codecs
import multiprocessing
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from zfx import 配置文件


def _进程补键(路径, 编号):
    return 配置文件.补齐默认配置(路径, {"采集": {f"任务{编号}": 编号}})


class 配置文件升级测试(TestCase):
    def setUp(self):
        临时 = TemporaryDirectory()
        self.addCleanup(临时.cleanup)
        self.路径 = Path(临时.name) / "设置.ini"

    def test_更新只改变所选值的字节(self):
        旧 = "; 文件注释\r\n[应用]\r\n  Enabled \t: yes   ; 调度开关\r\n  Name=abc#123\n\n# 末尾\n[界面]\r\nColor = blue"
        self.路径.write_bytes(codecs.BOM_UTF8 + 旧.encode())
        self.assertTrue(配置文件.批量写入配置项(self.路径, "应用", {"enabled": "no", "name": "xyz#345"}))
        self.assertEqual(self.路径.read_bytes(), codecs.BOM_UTF8 + 旧.replace("yes", "no").replace("abc#123", "xyz#345").encode())

    def test_写入新键和新节不会串节(self):
        self.路径.write_bytes(b"[one]\na:1\n[last]\nb=2")
        新增 = 配置文件.补齐默认配置(self.路径, {"new": {"n": 9}, "last": {"c": 3}, "one": {"d": 4}})
        self.assertEqual(新增, 3)
        self.assertEqual(配置文件.读取配置节(self.路径, "one"), {"a":"1","d":"4"})
        self.assertEqual(配置文件.读取配置节(self.路径, "last"), {"b":"2","c":"3"})
        self.assertEqual(配置文件.读取配置节(self.路径, "new"), {"n":"9"})
        self.assertFalse(self.路径.read_bytes().endswith(b"\n"))

    def test_只补缺项包含继承值空值与混合大小写(self):
        self.路径.write_text("[first]\nPort=0\nflag=false\nName=\n", encoding="utf-8")
        模板 = {"first":{"port":80,"FLAG":"yes","name":"hello","link":"new"}, "DEFAULT":{"Link":"base"}}
        self.assertEqual(配置文件.补齐默认配置(self.路径, 模板), 1)
        快照 = self.路径.read_bytes()
        self.assertEqual(配置文件.补齐默认配置(self.路径, 模板), 0)
        self.assertEqual(配置文件.读取配置节(self.路径, "first"), {"Link":"base","Port":"0","flag":"false","Name":""})
        self.assertEqual(self.路径.read_bytes(), 快照)
        self.assertEqual(配置文件.列出配置节(self.路径), ["first"])

    def test_添加键保留下一节标题与注释的相邻位置(self):
        文本 = "[worker]\r\ncount=1\r\n\r\n; 下一节控制界面\r\n[ui]\r\nsize=9"
        self.路径.write_bytes(文本.encode())
        self.assertTrue(配置文件.批量写入配置项(self.路径, "worker", {"new": "add"}))
        self.assertEqual(self.路径.read_bytes(), 文本.replace("count=1", "count=1\r\nnew = add").encode())

    def test_继承插值以及旧API保留百分号行为(self):
        self.路径.write_text("[DEFAULT]\nBase=home\n[Path]\nKey=%(base)s/dir\nPercent=25%%\n", encoding="utf-8")
        self.assertEqual(配置文件.读取配置节(self.路径, "Path"), {"Base":"home","Key":"home/dir","Percent":"25%"})
        self.assertTrue(配置文件.写配置项_UTF8(self.路径, "Path", "base", "root"))
        self.assertEqual(配置文件.读配置项_UTF8(self.路径, "Path", "key"), "root/dir")
        self.assertTrue(配置文件.删除配置项(self.路径, "Path", "BASE"))
        self.assertFalse(配置文件.删除配置项(self.路径, "Path", "BASE"))
        self.assertEqual(配置文件.读取配置节(self.路径, "Path")["Key"], "home/dir")

    def test_旧API沿用行内井号与分号为文本的规则(self):
        self.路径.write_text("; header\n[s]\nval = text ; literal\n", encoding="utf-8")
        self.assertEqual(配置文件.读配置项_UTF8(self.路径, "s", "val"), "text ; literal")
        self.assertTrue(配置文件.写配置项_UTF8(self.路径, "s", "VAL", "note # literal"))
        self.assertEqual(配置文件.读配置项_UTF8(self.路径, "s", "val"), "note # literal")
        self.assertEqual(配置文件.读取配置节(self.路径,"s")["val"], "note")

    def test_行尾注释与字面井号的区分(self):
        self.路径.write_text("[ui]\nColor = red  # 保留\n", encoding="utf-8")
        self.assertTrue(配置文件.批量写入配置项(self.路径, "ui", {"color":"#fff","other":";head"}))
        self.assertEqual(配置文件.读取配置节(self.路径, "ui"), {"Color":"#fff","other":";head"})
        self.assertIn("  # 保留", self.路径.read_text(encoding="utf-8"))
        快照 = self.路径.read_bytes()
        with redirect_stdout(StringIO()):
            self.assertFalse(配置文件.批量写入配置项(self.路径, "ui", {"other":"text ; literal"}))
        self.assertEqual(self.路径.read_bytes(), 快照)

    def test_多行键缩进注释空行与无结尾换行(self):
        旧 = "[s]\r\n  value: first\r\n\t\t    second ; tail\r\n# mid\r\n        third"
        self.路径.write_bytes(旧.encode())
        self.assertTrue(配置文件.批量写入配置项(self.路径,"s",{"VALUE":"one\ntwo"}))
        新 = self.路径.read_bytes().decode()
        self.assertIn("; tail", 新)
        self.assertIn("# mid", 新)
        self.assertEqual(配置文件.读取配置节(self.路径, "s"), {"value":"one\ntwo"})
        self.路径.write_bytes(b"[s]\nv=1\n  2")
        self.assertTrue(配置文件.批量写入配置项(self.路径,"s",{"v":3}))
        self.assertEqual(self.路径.read_bytes(), b"[s]\nv=3")

    def test_同一值不重排已有多行与注释(self):
        旧 = b"[s]\nvalue: one   ; first\n\n    two ; keep\nother=x\n"
        self.路径.write_bytes(旧)
        self.assertTrue(配置文件.批量写入配置项(self.路径, "s", {"VALUE":"one\n\ntwo"}))
        self.assertEqual(self.路径.read_bytes(), 旧)

    def test_类型回退及中英文开关(self):
        self.路径.write_text("[s]\nnum=0012\nbad=2.5\nflag=OFF\nzh=开启\nneg=-7\n", encoding="utf-8")
        self.assertEqual(配置文件.读取整数(self.路径, "s", "Num"), 12)
        self.assertEqual(配置文件.读取整数(self.路径, "s", "neg"), -7)
        self.assertEqual(配置文件.读取整数(self.路径, "s", "bad", 99), 99)
        self.assertIs(配置文件.读取开关(self.路径, "s", "flag", True), False)
        self.assertIs(配置文件.读取开关(self.路径, "s", "zh"), True)
        self.assertIsNone(配置文件.读取开关(self.路径, "s", "num"))
        self.assertIs(配置文件.读取开关(self.路径, "missing", "zh", False), False)

    def test_删除节或显式多行选项仅影响指定数据(self):
        原 = "[s]\na=one\n  two\n# 独立注释\nb=three\n[t]\nx=y\n"
        self.路径.write_bytes(原.encode())
        with redirect_stdout(StringIO()):
            self.assertFalse(配置文件.删除配置项(self.路径, "s", None))
        self.assertEqual(self.路径.read_bytes(), 原.encode())
        self.assertTrue(配置文件.删除配置项(self.路径, "s", "A"))
        self.assertEqual(配置文件.读取配置节(self.路径, "s"), {"b":"three"})
        self.assertTrue(配置文件.删除配置节(self.路径, "s"))
        self.assertEqual(self.路径.read_bytes(), "# 独立注释\n[t]\nx=y\n".encode())
        self.assertFalse(配置文件.删除配置节(self.路径, "s"))
        self.assertFalse(配置文件.删除配置节(self.路径, "DEFAULT"))

    def test_物理编码与字节序(self):
        旧 = "[s]\r\n色=绿\r\n"
        for 编码, 读编码, 标记 in [
            ("utf-8","utf-8-sig",b""), ("utf-8","utf-8",codecs.BOM_UTF8),
            ("utf-16-be","utf-16",codecs.BOM_UTF16_BE), ("gbk","gbk",b""),
        ]:
            with self.subTest(编码=编码,标记=标记):
                self.路径.write_bytes(标记 + 旧.encode(编码))
                self.assertTrue(配置文件.批量写入配置项(self.路径,"s",{"色":"白"},编码=读编码))
                self.assertEqual(self.路径.read_bytes(), 标记 + 旧.replace("绿","白").encode(编码))

    def test_无效的后续项或写盘失败整批不提交(self):
        原稿 = b"[s]\none=before\n"
        self.路径.write_bytes(原稿)
        错误项 = [{"other":"x","one":"25%"},{"改\n名":"x"},{"Key":1,"key":2},
                  {"不能编码":"\ud800"},{"k":"v\n# lost"}]
        with redirect_stdout(StringIO()):
            for 设置 in 错误项:
                self.assertFalse(配置文件.批量写入配置项(self.路径, "s", 设置))
                self.assertEqual(self.路径.read_bytes(), 原稿)
            self.assertIsNone(配置文件.补齐默认配置(self.路径, {"s":{"new":1}, "bad":3}))
            with patch("os.replace", side_effect=PermissionError):
                self.assertFalse(配置文件.删除配置节(self.路径, "s"))
        self.assertEqual(self.路径.read_bytes(), 原稿)
        self.assertEqual(list(self.路径.parent.iterdir()), [self.路径])

    def test_空映射和缺失文件(self):
        self.assertEqual(配置文件.补齐默认配置(self.路径, {}), 0)
        self.assertTrue(配置文件.批量写入配置项(self.路径, "s", {}))
        self.assertFalse(self.路径.exists())
        self.assertIsNone(配置文件.读取整数(self.路径,"s","x"))
        self.assertTrue(配置文件.批量写入配置项(self.路径, "s", {"x":1}))
        self.assertEqual(配置文件.读取整数(self.路径, "s", "x"), 1)

    def test_多进程同时补键不丢失(self):
        环境 = multiprocessing.get_context("spawn")
        with 环境.Pool(3) as 池:
            数量 = 池.starmap(_进程补键, [(self.路径, i) for i in range(15)])
        self.assertEqual(数量, [1] * 15)
        self.assertEqual(len(配置文件.读取配置节(self.路径, "采集")), 15)
