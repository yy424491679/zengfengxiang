"""核对纯文本拆分、行处理与 CSV 引号规则。"""

import unittest

from zfx.文本.多分隔符拆分 import 多分隔符拆分
from zfx.文本.拼接文本 import 拼接文本
from zfx.文本.按长度分块 import 按长度分块
from zfx.文本.按行去重 import 按行去重
from zfx.文本.排序文本行 import 排序文本行
from zfx.文本.筛选文本行 import 筛选文本行
from zfx.文本.统计行频 import 统计行频
from zfx.文本.解析分隔表格 import 解析分隔表格
from zfx.文本.解析键值行 import 解析键值行
from zfx.文本.逐行添加前后缀 import 逐行添加前后缀


class 拆分与拼接测试(unittest.TestCase):
    def test_分隔符按字面和最长匹配(self):
        分隔 = (项 for 项 in ["|", "||", ".", "*"])
        self.assertEqual(多分隔符拆分("甲||乙.丙*丁|", 分隔, 保留空项=True), ["甲", "乙", "丙", "丁", ""])
        self.assertEqual(多分隔符拆分("甲/|乙|丙", "/|"), ["甲", "乙|丙"])

    def test_最多次数与空项(self):
        self.assertEqual(多分隔符拆分(",a,b,c", ",", 最多拆分次数=1), ["a,b,c"])
        self.assertEqual(多分隔符拆分("", ",", 保留空项=True), [""])
        self.assertEqual(多分隔符拆分("", ","), [])
        self.assertEqual(多分隔符拆分(",a", ",", 最多拆分次数=0), [",a"])
        for 非法 in ("", [], [";", ""]):
            with self.subTest(非法=非法), self.assertRaises(ValueError):
                多分隔符拆分("a", 非法)
        with self.assertRaises(ValueError):
            多分隔符拆分("a", ",", 最多拆分次数=-1)

    def test_字符分块及余数(self):
        self.assertEqual(按长度分块("🙂甲🙂", 2), ["🙂甲", "🙂"])
        self.assertEqual(按长度分块("甲", 2, 保留不足一块=False), [])
        self.assertEqual(按长度分块("甲乙", 2, 保留不足一块=False), ["甲乙"])
        self.assertEqual(按长度分块("", 1), [])
        for 长度 in (0, -2, True):
            with self.assertRaises(ValueError):
                按长度分块("甲", 长度)

    def test_拼接生成器与空项目(self):
        self.assertEqual(拼接文本(iter(["", "甲", "", " "] ), ","), ",甲,, ")
        self.assertEqual(拼接文本(["", "甲", " "], ",", 跳过空项=True), "甲, ")
        for 非法 in ("甲", ["甲", 0]):
            with self.assertRaises(TypeError):
                拼接文本(非法, 跳过空项=True)


class 行处理测试(unittest.TestCase):
    def test_多关键词任一匹配与排除(self):
        文本 = " Straße\r\ninfo\n\nerror\rWArN\n"
        self.assertEqual(筛选文本行(文本, ["strasse", "warn"], 区分大小写=False), [" Straße", "WArN"])
        self.assertEqual(筛选文本行(文本, [], 排除=True), [" Straße", "info", "", "error", "WArN"])
        with self.assertRaises(ValueError):
            筛选文本行(文本, [""])

    def test_首项去重与混合换行(self):
        self.assertEqual(按行去重(" a\r\na\nA\r\n\r\n"), [" a", "a", "A", ""])
        self.assertEqual(按行去重(" Straße \nSTRASSE\n\n\n", 区分大小写=False, 忽略首尾空白=True), [" Straße ", ""])
        self.assertEqual(按行去重(""), [])

    def test_稳定自然排序及超长数字(self):
        self.assertEqual(排序文本行("图2\n图10\n图02", 数字自然排序=True), ["图2", "图02", "图10"])
        self.assertEqual(排序文本行("a1\nA01\nb2", 数字自然排序=True, 区分大小写=False, 降序=True), ["b2", "a1", "A01"])
        长数 = "9" * 5000
        self.assertEqual(排序文本行(长数 + "\n2\n", 数字自然排序=True), ["2", 长数])
        self.assertEqual(排序文本行("z\n\na\n"), ["", "a", "z"])

    def test_频数保留首次写法与空白区别(self):
        文本 = "É\né\r\n\n \nÉ\n"
        self.assertEqual(list(统计行频(文本, 区分大小写=False).items()), [("É", 3), ("", 1), (" ", 1)])
        self.assertEqual(统计行频("\n \n\n", 忽略空行=True), {" ": 1})
        self.assertEqual(统计行频(""), {})

    def test_添加前后缀保留各种行结束符(self):
        for 结束符 in ("\n", "\r", "\r\n", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
            with self.subTest(结束符=repr(结束符)):
                self.assertEqual(逐行添加前后缀("甲" + 结束符 + 结束符, "[", "]"),
                                 "[甲]" + 结束符 + "[]" + 结束符)
                self.assertEqual(逐行添加前后缀("甲" + 结束符 + 结束符, "[", "]", 跳过空行=True),
                                 "[甲]" + 结束符 + 结束符)
        self.assertEqual(逐行添加前后缀("", "-", "!"), "")
        self.assertEqual(逐行添加前后缀("文", "-", "!"), "-文!")

    def test_非法开关不默认为真(self):
        for 函数, 参数, 开关 in ((按行去重, (), "忽略首尾空白"), (排序文本行, (), "降序"),
                          (逐行添加前后缀, (), "跳过空行"), (统计行频, (), "忽略空行"),
                          (筛选文本行, ("甲",), "排除")):
            with self.subTest(函数=函数), self.assertRaises(TypeError):
                函数("甲", *参数, **{开关: "是"})


class 结构文本测试(unittest.TestCase):
    def test_解析键值行_注释_空值和多字符分隔(self):
        原文 = "\n  # 一行注释\n名称 => 河 # 蓝\n条件=>A=>B\n状态=>  \r\n"
        self.assertEqual(解析键值行(原文, "=>"), {"名称": "河 # 蓝", "条件": "A=>B", "状态": ""})
        self.assertEqual(解析键值行(" #x = y ", 注释前缀=None, 去除首尾空白=False), {" #x ": " y "})
        self.assertEqual(解析键值行("  \r\n# 单独注释"), {})

    def test_重复键策略及错误行号(self):
        原文 = "a=1\nb=2\na=3\n"
        self.assertEqual(list(解析键值行(原文, 重复键="保留末个").items()), [("a", "3"), ("b", "2")])
        self.assertEqual(解析键值行(原文, 重复键="保留首个"), {"a": "1", "b": "2"})
        with self.assertRaisesRegex(ValueError, "第 3 行"):
            解析键值行(原文)
        for 非法 in ("\n缺分隔符", "\n =值"):
            with self.assertRaisesRegex(ValueError, "第 2 行"):
                解析键值行(非法)

    def test_引号内的分隔符_换行及引号(self):
        原文 = 'a,b,备注\r\n001,7,"行1,甲\r\n行2 ""ok"""\r\n'
        self.assertEqual(解析分隔表格(原文), [["a", "b", "备注"], ["001", "7", '行1,甲\r\n行2 "ok"']])
        self.assertEqual(解析分隔表格("A\t'B\tC'\n", "\t", 引号字符="'"), [["A", "B\tC"]])

    def test_空表_空行_空字段和可变列数(self):
        self.assertEqual(解析分隔表格(""), [])
        self.assertEqual(解析分隔表格('\r\n""\r\n,\r\nx,\r\n'), [[], [""], ["", ""], ["x", ""]])
        self.assertEqual(解析分隔表格('\r\n""\r\n,\n', 跳过空行=True), [[""], ["", ""]])

    def test_损坏的表格与解析参数(self):
        with self.assertRaisesRegex(ValueError, "物理行 2"):
            解析分隔表格('头\n"没有结束')
        for 参数 in ({"分隔符": "||"}, {"分隔符": "\n"}, {"分隔符": '"'}):
            with self.assertRaises(ValueError):
                解析分隔表格("甲", **参数)

