"""核对字符规范化、精确遮盖和中文切片的边界。"""

import unittest
import unicodedata
from itertools import product

from zfx.文本.规范化字符 import 规范化字符
from zfx.文本.全角转半角 import 全角转半角
from zfx.文本.半角转全角 import 半角转全角
from zfx.文本.整理空白 import 整理空白
from zfx.文本.统一换行 import 统一换行
from zfx.文本.移除控制字符 import 移除控制字符
from zfx.文本.遮盖文本 import 遮盖文本
from zfx.文本.截断文本 import 截断文本
from zfx.文本.截取文本 import 截取文本


class 文本规范化测试(unittest.TestCase):
    def test_规范化四种形式与组合字符(self):
        原文 = "⑧　Ａe\u0301éµ"
        for 形式 in ["NFC", "NFD", "NFKC", "NFKD"]:
            self.assertEqual(规范化字符(原文, 形式.lower()), unicodedata.normalize(形式, 原文))
        self.assertEqual(规范化字符("e\u0301"), "é")
        self.assertEqual(规范化字符("①"), "①")
        self.assertEqual(规范化字符("①", "NFKC"), "1")
        with self.assertRaises(ValueError):
            规范化字符("", "未知")

    def test_ASCII全套双向可逆(self):
        半角 = "".join(chr(码) for 码 in range(32, 127))
        全角 = "\u3000" + "".join(chr(码) for 码 in range(0xFF01, 0xFF5F))
        self.assertEqual(全角转半角(全角), 半角)
        self.assertEqual(半角转全角(半角), 全角)
        self.assertEqual(全角转半角(半角转全角(半角)), 半角)
        其余 = "中。カｶ👩\u200d💻\t\n\x7f"
        self.assertEqual(全角转半角(其余), 其余)
        self.assertEqual(半角转全角(其余), 其余)

    def test_整理空白和空行(self):
        原文 = "\u2028  甲\t\u00a0乙　 \r\n\r\n  丙　\n"
        self.assertEqual(整理空白(原文), "甲 乙 丙")
        self.assertEqual(整理空白(原文, 保留分行=True), "\n甲 乙\n\n丙\n")
        self.assertEqual(整理空白("", 保留分行=True), "")
        self.assertEqual(整理空白(" \t\r　", 保留分行=True), "\n")

    def test_换行识别与Python一致(self):
        for 符号, 换行 in product(
            ["\r\n", "\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"],
            ["\n", "\r\n", "\r"],
        ):
            with self.subTest(符号=repr(符号), 换行=repr(换行)):
                self.assertEqual(统一换行("甲" + 符号 + "乙" + 符号, 换行), "甲" + 换行 + "乙" + 换行)
        self.assertEqual(统一换行("\r\n\r\n"), "\n\n")
        self.assertEqual(统一换行("  "), "  ")
        with self.assertRaises(ValueError):
            统一换行("没有换行", "")

    def test_控制字符按选项处理且保留组合表情(self):
        原文 = "👩\u200d💻♥\ufe0f\x00\x07\x7f\x85\r\n\t"
        表情 = "👩\u200d💻♥\ufe0f"
        self.assertEqual(移除控制字符(原文), 表情 + "\r\n\t")
        self.assertEqual(移除控制字符(原文, 保留换行=False), 表情 + "\t")
        self.assertEqual(移除控制字符(原文, 保留制表=False), 表情 + "\r\n")
        self.assertEqual(移除控制字符(原文, 保留换行=False, 保留制表=False), 表情)
        self.assertEqual(移除控制字符("\u2028\u2029"), "\u2028\u2029")

    def test_遮盖仅呈现允许的长度(self):
        self.assertEqual(遮盖文本("13812345678", 3, 4), "138****5678")
        self.assertEqual(遮盖文本("ABC", 保留开头=1), "A**")
        self.assertEqual(遮盖文本("ABC", 保留结尾=1), "**C")
        self.assertEqual(遮盖文本("ABC", 2, 1), "***")
        self.assertEqual(遮盖文本("ABC", 10, 11, 遮盖符="●"), "●●●")
        self.assertEqual(遮盖文本("", 1, 2), "")
        for 值 in ["", "**"]:
            with self.assertRaises(ValueError):
                遮盖文本("ABC", 遮盖符=值)
        with self.assertRaises(ValueError):
            遮盖文本("ABC", -1)

    def test_截断长度和省略号(self):
        for 输入, 上限, 尾缀, 预期 in [
            ("", 3, "…", ""), ("订单", 2, "...", "订单"), ("订单01", 3, "…", "订单…"),
            ("订单01", 3, "", "订单0"), ("订单01", 2, "...", ".."), ("订单01", 0, "…", ""),
            ("甲👩\u200d💻乙", 2, "", "甲👩"),
        ]:
            self.assertEqual(截断文本(输入, 上限, 尾缀), 预期)
            self.assertLessEqual(len(预期), 上限)
        with self.assertRaises(ValueError):
            截断文本("订单", -1)

    def test_切片完整遵循Python(self):
        文本 = "春😀夏秋冬"
        for 开始, 结束, 步长 in product([None, -9, -1, 0, 2, 19], [None, -8, 0, 1, 15], [None, -3, -1, 1, 2]):
            self.assertEqual(截取文本(文本, 开始, 结束, 步长), 文本[开始:结束:步长])
        with self.assertRaises(ValueError):
            截取文本(文本, 步长=0)
        with self.assertRaises(TypeError):
            截取文本(文本, 0.5)

    def test_错误类型不会被静默转换(self):
        for 函数, 参数, 命名参数 in [
            (规范化字符, (None,), {}), (规范化字符, ("项", None), {}),
            (全角转半角, (12,), {}), (半角转全角, (b"",), {}),
            (整理空白, (b"a",), {}), (整理空白, ("a",), {"保留分行": 1}),
            (统一换行, (1,), {}), (统一换行, ("a", None), {}),
            (移除控制字符, (42,), {}), (移除控制字符, ("a",), {"保留制表": 0}),
            (遮盖文本, ("A", True), {}), (遮盖文本, ("A",), {"遮盖符": None}),
            (截断文本, ("A", True), {}), (截断文本, ("A", 0, None), {}),
            (截取文本, ([],), {}),
        ]:
            with self.subTest(函数=函数.__name__, 参数=参数), self.assertRaises(TypeError):
                函数(*参数, **命名参数)


if __name__ == "__main__":
    unittest.main()
