"""检查中文文本查找、标记配对和替换的边界。"""
import itertools
import re
import unittest

from zfx.文本.批量替换 import 批量替换
from zfx.文本.提取全部标记之间 import 提取全部标记之间
from zfx.文本.提取成对内容 import 提取成对内容
from zfx.文本.查找位置 import 查找位置
from zfx.文本.查找全部位置 import 查找全部位置
from zfx.文本.正则替换 import 正则替换
from zfx.文本.正则查找 import 正则查找
from zfx.文本.截取标记之间 import 截取标记之间
from zfx.文本.统计出现次数 import 统计出现次数


class 文本查找替换测试(unittest.TestCase):
    def test_Unicode原文下标和切片始终一致(self):
        原文 = "İß😀e\u0301A.a.A"
        self.assertEqual(查找全部位置(原文, "a", 忽略大小写=True), [5, 7, 9])
        self.assertEqual(查找位置(原文, ".", 0), 6)
        self.assertEqual(查找位置(原文, "ss", 忽略大小写=True), -1)
        self.assertEqual(查找位置(原文, "é"), -1)
        self.assertEqual(查找位置(原文, "a", -2, 忽略大小写=True), 9)

    def test_起始位置含极端值(self):
        for 忽略 in (False, True):
            self.assertEqual(查找位置("a", "a", 10**100, 忽略大小写=忽略), -1)
            self.assertEqual(查找位置("a", "a", -10**100, 忽略大小写=忽略), 0)
            self.assertIsNone(截取标记之间("[a]", "[", "]", 起始位置=10**100, 忽略大小写=忽略))
            self.assertEqual(截取标记之间("[a]", "[", "]", 起始位置=-10**100, 忽略大小写=忽略), "a")

    def test_重叠及字面标点总数(self):
        for 允许, 预期 in [(False, [0, 2]), (True, [0, 1, 2])]:
            self.assertEqual(查找全部位置("....", "..", 允许重叠=允许), 预期)
            self.assertEqual(统计出现次数("....", "..", 允许重叠=允许), len(预期))
        for 长 in range(5):
            for 字 in itertools.product("aB", repeat=长):
                原 = "".join(字)
                预期 = [i for i in range(长) if 原[i:i+2].lower() == "ab"]
                self.assertEqual(查找全部位置(原, "AB", 忽略大小写=True), 预期)
                self.assertEqual(统计出现次数(原, "AB", 忽略大小写=True), len(预期))

    def test_原文空及关键词错误(self):
        for 函数, 空结果 in ((查找位置, -1), (查找全部位置, []), (统计出现次数, 0)):
            self.assertEqual(函数("", "a"), 空结果)
            with self.assertRaises(ValueError):
                函数("abc", "")
            with self.assertRaises(TypeError):
                函数(None, "")
            with self.assertRaises(TypeError):
                函数("abc", "a", 忽略大小写=1)

    def test_左右标记相同与不闭合(self):
        原文 = '"甲""""丙""尾'
        self.assertEqual(提取全部标记之间(原文, '"', '"'), ["甲", "", "丙"])
        self.assertIsNone(截取标记之间("a[", "[", "]"))
        self.assertEqual(截取标记之间("[]", "[", "]"), "")
        self.assertEqual(提取全部标记之间("[甲][", "[", "]"), ["甲"])
        self.assertEqual(提取全部标记之间("", "[", "]"), [])

    def test_标记按原文截取保留跨行文本(self):
        原 = "İ:BEGinA\nßEND / beginBend"
        self.assertEqual(截取标记之间(原, "begin", "end", 忽略大小写=True), "A\nß")
        self.assertEqual(截取标记之间(原, "begin", "end", 起始位置=-9, 忽略大小写=True), "B")
        self.assertEqual(提取全部标记之间(原, "begin", "end", 忽略大小写=True), ["A\nß", "B"])
        for 函数 in (截取标记之间, 提取全部标记之间):
            with self.assertRaises(ValueError):
                函数("", "", "x")
            with self.assertRaises(ValueError):
                函数("", "x", "")

    def test_嵌套按原文顺序输出(self):
        s = "甲(乙(丙)()丁)戊(己)"
        self.assertEqual(提取成对内容(s), ["乙(丙)()丁", "己"])
        self.assertEqual(提取成对内容(s, 包含内层=True), ["乙(丙)()丁", "丙", "", "己"])
        self.assertEqual(提取成对内容(s, 保留标记=True), ["(乙(丙)()丁)", "(己)"])
        self.assertEqual(提取成对内容("<a</", "<", "</"), ["a"])
        self.assertEqual(提取成对内容("["*5000+"]"*5000, "[", "]"), ["["*4999+"]"*4999])

    def test_不配对报告原始位置(self):
        for 文本, 错位 in [("😀甲)", 2), ("a(b(", 3)]:
            with self.assertRaisesRegex(ValueError, "下标 "+str(错位)):
                提取成对内容(文本)
        with self.assertRaises(ValueError):
            提取成对内容("", "", "]")
        with self.assertRaises(ValueError):
            提取成对内容("", '"', '"')
        self.assertEqual(提取成对内容("无括号"), [])

    def test_批量替换优先最长且不连锁(self):
        self.assertEqual(批量替换("ABCAB", {"A":"x", "AB":"ABC", "ABC":"AB"}), "ABABC")
        self.assertEqual(批量替换("ababa", {"aba":"X", "ab":"Y"}), "Xba")
        self.assertEqual(批量替换(".+.", {".":r"\1", "+":""}), r"\1\1")
        self.assertEqual(批量替换("", {"a":"b"}, 最大替换次数=10**100), "")

    def test_替换表边界和次数(self):
        self.assertEqual(批量替换("abc", {}), "abc")
        self.assertEqual(批量替换("aaa", {"a":"b"}, 最大替换次数=0), "aaa")
        self.assertEqual(批量替换("aaa", {"a":"b"}, 最大替换次数=2), "bba")
        with self.assertRaises(ValueError):
            批量替换("abc", {"":"x"}, 最大替换次数=0)
        with self.assertRaises(TypeError):
            批量替换("abc", {"a":None})

    def test_正则查找区分无匹配_空组_未参与(self):
        self.assertEqual(正则查找("A A1", r"A(?P<编号>\d+)?", 分组="编号"), [None, "1"])
        self.assertEqual(正则查找("A A1", r"A(\d*)", 分组=1), ["", "1"])
        self.assertEqual(正则查找("", r"A"), [])
        self.assertEqual(正则查找("甲", ""), ["", ""])
        self.assertEqual(正则查找("甲", r"(甲)"), ["甲"])
        for 组 in [1, -1, "不存在"]:
            with self.assertRaises(IndexError):
                正则查找("", r"x", 分组=组)

    def test_正则行及捕获替换(self):
        self.assertEqual(正则查找("X\nY", "^y$", 多行=True, 忽略大小写=True), ["Y"])
        self.assertEqual(正则查找("甲\n乙", "甲.乙", 跨行=True), ["甲\n乙"])
        self.assertEqual(正则替换("A07;B02", r"(?P<类>[A-Z])(\d+)", r"\g<2>-\g<类>", 最大替换次数=1), "07-A;B02")
        self.assertEqual(正则替换("甲", "", "|", 最大替换次数=10**100), "|甲|")
        self.assertEqual(正则替换("甲", "", "-", 最大替换次数=0), "甲")
        self.assertEqual(正则替换("", "", "+", 最大替换次数=1), "+")

    def test_正则错误和错误上限(self):
        for 函数, 参数 in [(正则查找, ("", "(")), (正则替换, ("", "(", "a"))]:
            with self.assertRaises(re.error):
                函数(*参数)
        with self.assertRaises(re.error):
            正则替换("", "(a)", r"\2", 最大替换次数=0)
        for 函数, 参数 in [(正则替换, ("abc","b","c")), (批量替换, ("abc", {"a":"b"}))]:
            with self.assertRaises(ValueError):
                函数(*参数, 最大替换次数=-1)
            with self.assertRaises(TypeError):
                函数(*参数, 最大替换次数=True)
