"""按行合并、拆分的格式边界及失败恢复。"""

import importlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from zfx.文本文件.合并文本文件 import 合并文本文件
from zfx.文本文件.按行数拆分文件 import 按行数拆分文件


class 按行合并拆分测试(unittest.TestCase):
    def setUp(self):
        环境 = TemporaryDirectory()
        self.addCleanup(环境.cleanup)
        self.根 = Path(环境.name)
        self.甲 = self.根 / "甲.txt"
        self.乙 = self.根 / "乙.txt"
        self.输出 = self.根 / "结果"
        self.甲.write_bytes(b"a\r\nb")
        self.乙.write_bytes(b"\n \r")

    def test_合并保持输入顺序和逻辑行边界(self):
        self.assertEqual(合并文本文件(iter([self.甲, self.乙]), self.输出), 4)
        self.assertEqual(self.输出.read_bytes(), b"a\nb\n\n \n")
        self.assertEqual(合并文本文件([self.乙, self.甲, self.甲], self.输出, 换行符="\r\n"), 6)
        self.assertEqual(self.输出.read_bytes(), b"\r\n \r\na\r\nb\r\na\r\nb\r\n")

    def test_合并空输入和原地合并(self):
        self.assertEqual(合并文本文件([], self.输出), 0)
        self.assertEqual(self.输出.read_bytes(), b"")
        self.assertEqual(合并文本文件([self.输出, self.甲], self.甲, 换行符="\r"), 2)
        self.assertEqual(self.甲.read_bytes(), b"a\rb\r")

    def test_合并读取错误和输入枚举错误均保留原件(self):
        self.输出.write_bytes(b"OLD")

        def 输入清单():
            yield self.甲
            raise RuntimeError("模拟上游生成器中断")

        for 文件集, 异常 in [([self.甲, self.根 / "缺失"], FileNotFoundError), (输入清单(), RuntimeError)]:
            with self.subTest(异常=异常), self.assertRaises(异常):
                合并文本文件(文件集, self.输出)
            self.assertEqual(self.输出.read_bytes(), b"OLD")
        self.assertEqual(set(self.根.iterdir()), {self.甲, self.乙, self.输出})

    def test_合并验证参数和编码(self):
        with self.assertRaises(TypeError):
            合并文本文件(str(self.甲), self.输出)
        with self.assertRaises(ValueError):
            合并文本文件([self.甲], self.输出, 换行符="")
        self.甲.write_text("甲", encoding="utf-16")
        self.乙.write_text("乙", encoding="utf-16")
        self.assertEqual(合并文本文件([self.甲, self.乙], self.输出, 编码="utf-16"), 2)
        self.assertEqual(self.输出.read_text(encoding="utf-16"), "甲\n乙\n")

    def test_拆分保持换行和末行并按序返回(self):
        self.甲.write_bytes(b"a\r\n \n\rb\rc")
        分片 = 按行数拆分文件(self.甲, self.输出, 2)
        self.assertEqual([p.name for p in 分片], ["000001.txt", "000002.txt", "000003.txt"])
        self.assertEqual([p.read_bytes() for p in 分片], [b"a\r\n \n", b"\rb\r", b"c"])
        self.assertEqual(b"".join(p.read_bytes() for p in 分片), self.甲.read_bytes())

    def test_恰好分完或空文件不生成额外分片(self):
        self.甲.write_bytes(b"a\nb\n")
        self.assertEqual(len(按行数拆分文件(self.甲, self.输出, 2)), 1)
        self.乙.write_bytes(b"")
        空输出 = self.根 / "空输出"
        self.assertEqual(按行数拆分文件(self.乙, 空输出, 2), [])
        self.assertTrue(空输出.is_dir())
        self.assertEqual(list(空输出.iterdir()), [])

    def test_拒绝空目录非空目录及普通文件(self):
        self.输出.mkdir()
        with self.assertRaises(FileExistsError):
            按行数拆分文件(self.甲, self.输出, 1)
        原件 = self.输出 / "保留.txt"
        原件.write_bytes(b"old")
        with self.assertRaises(FileExistsError):
            按行数拆分文件(self.甲, self.输出, 1)
        with self.assertRaises(FileExistsError):
            按行数拆分文件(self.甲, self.乙, 1)
        self.assertEqual(原件.read_bytes(), b"old")

    def test_并发创建的空目录不会被覆盖(self):
        模块 = importlib.import_module("zfx.文本文件.按行数拆分文件")

        def 读取时另建目录(*参数, **选项):
            self.输出.mkdir()
            return open(*参数, **选项)

        with patch.object(模块, "open", side_effect=读取时另建目录, create=True):
            with self.assertRaises(FileExistsError):
                按行数拆分文件(self.甲, self.输出, 1)
        self.assertEqual(list(self.输出.iterdir()), [])

    def test_后一片写失败清理先前分片(self):
        原打开 = Path.open

        def 尝试打开(路径, *参数, **选项):
            if 路径.name == "000002.txt":
                raise OSError("模拟磁盘不可写")
            return 原打开(路径, *参数, **选项)

        with patch.object(Path, "open", 尝试打开), self.assertRaises(OSError):
            按行数拆分文件(self.甲, self.输出, 1)
        self.assertFalse(self.输出.exists())
        self.assertEqual(set(self.根.iterdir()), {self.甲, self.乙})

    def test_错误参数和解码异常不发布目标(self):
        for 数量, 类型 in [(False, TypeError), (1.5, TypeError), (-1, ValueError), (0, ValueError)]:
            with self.subTest(数量=数量), self.assertRaises(类型):
                按行数拆分文件(self.甲, self.输出, 数量)
        self.甲.write_bytes(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            按行数拆分文件(self.甲, self.输出, 2)
        self.assertEqual(set(self.根.iterdir()), {self.甲, self.乙})

    def test_带编码头的分片均可独立打开(self):
        self.甲.write_text("甲\n乙\n丙", encoding="utf-16")
        文件 = 按行数拆分文件(self.甲, self.输出, 1, 编码="utf-16")
        self.assertEqual([p.read_text(encoding="utf-16") for p in 文件], ["甲\n", "乙\n", "丙"])


if __name__ == "__main__":
    unittest.main()
