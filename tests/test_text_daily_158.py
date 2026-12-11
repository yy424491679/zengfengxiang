import contextlib
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from zfx import 文本文件 as 文本


class 文本日常测试(unittest.TestCase):
    def setUp(self):
        self.临时 = TemporaryDirectory()
        self.addCleanup(self.临时.cleanup)
        self.目录 = Path(self.临时.name)
        self.源, self.目标 = self.目录 / "源.txt", self.目录 / "结果.txt"
        self.源.write_bytes("甲\r\n\r乙\n ERR 甲".encode())

    def test_分批保留换行和空行(self):
        self.assertEqual(list(文本.分批读取(self.源, 3)), [["甲", "", "乙"], [" ERR 甲"]])
        with contextlib.closing(文本.分批读取(self.源, 2, 保留换行=True)) as 批:
            self.assertEqual(next(批), ["甲\r\n", "\r"])
        self.源.unlink()  # Windows 上可以立即移除，证明输入句柄已经释放。
        for 无效 in (True, -1, 0, 1.5):
            with self.assertRaises(ValueError):
                list(文本.分批读取(self.源, 无效))

    def test_搜索与原地筛选(self):
        self.assertEqual(list(文本.查找匹配行(self.源, r"^\s*err", 正则=True, 忽略大小写=True)),
                         [(4, " ERR 甲")])
        self.assertEqual(文本.筛选行到文件(self.源, self.源, "甲"), 2)
        self.assertEqual(self.源.read_bytes(), "甲\r\n ERR 甲".encode())
        self.assertEqual(文本.筛选行到文件(self.源, self.目标, "甲", 反选=True), 0)
        self.assertEqual(self.目标.read_bytes(), b"")

    def test_异常保住原件(self):
        self.目标.write_bytes(b"old")
        with self.assertRaises(re.error):
            文本.筛选行到文件(self.源, self.目标, "[", 正则=True)
        with self.assertRaises(UnicodeEncodeError):
            文本.转换文本编码(self.源, "utf-8", "ascii", 输出路径=self.目标)
        self.assertEqual(self.目标.read_bytes(), b"old")
        self.assertEqual(sorted(self.目录.glob(".zfx-*")), [])

    def test_编码保留结束符及大块边界(self):
        内容 = ("甲乙丙\r\n新\r旧\n" * 18000) + "尾"
        self.源.write_bytes(内容.encode("utf-16"))
        self.assertEqual(文本.转换文本编码(self.源, "utf-16", "utf-8-sig"), self.源)
        self.assertEqual(self.源.read_bytes(), 内容.encode("utf-8-sig"))
        self.assertEqual(文本.转换文本编码(self.源, "utf-8-sig", "gb18030", 输出路径=self.目标), self.目标)
        self.assertEqual(self.目标.read_bytes(), 内容.encode("gb18030"))

    def test_追加去重新建及重跑(self):
        self.assertEqual(文本.追加不重复行(self.目标, []), 0)
        self.assertFalse(self.目标.exists())
        原 = b"X\r\nX\r\nA"
        self.目标.write_bytes(原)
        self.assertEqual(文本.追加不重复行(self.目标, ["A", "X"]), 0)
        self.assertEqual(self.目标.read_bytes(), 原)
        self.assertEqual(文本.追加不重复行(self.目标, iter([" A", "A\n", "", " ", " A"])), 3)
        self.assertEqual(self.目标.read_bytes(), 原+b"\r\n A\r\n\r\n \r\n")

    def test_新增记录失败不改变旧内容(self):
        self.目标.write_bytes(b"old")
        for 错误行, 错误类 in [("甲\n乙", ValueError), ("甲\n\r", ValueError), (None, TypeError)]:
            with self.assertRaises(错误类):
                文本.追加不重复行(self.目标, ["first", 错误行])
            self.assertEqual(self.目标.read_bytes(), b"old")
        with patch("os.replace", side_effect=OSError("磁盘已满")), self.assertRaises(OSError):
            文本.追加不重复行(self.目标, ["another"])
        self.assertEqual(list(self.目录.glob(".zfx-*")), [])
        self.assertEqual(self.目标.read_bytes(), b"old")

    def test_多个线程同时追加(self):
        with ThreadPoolExecutor(4) as 池:
            任务 = [池.submit(文本.追加不重复行, self.目标, ["共用", str(号)]) for 号 in range(8)]
            self.assertEqual(sum(项.result() for 项 in 任务), 9)
        self.assertEqual(len(self.目标.read_text(encoding="utf-8").splitlines()), 9)

    def test_磁盘索引在旧条目和新输入之间精确去重(self):
        self.目标.write_bytes("乙\n猫\x00尾\n猫\n".encode())
        self.assertEqual(文本.追加不重复行(self.目标, ["猫", "猫\x00头", "乙", "猫\x00头"],
                                            使用磁盘索引=True), 1)
        self.assertEqual(self.目标.read_bytes(), "乙\n猫\x00尾\n猫\n猫\x00头\n".encode())
