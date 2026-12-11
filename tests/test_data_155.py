"""2.0.155 数据函数回归。用真实子包检查兼容入口，独立验证公开函数。"""

import copy
from datetime import datetime
import hashlib
import importlib
import importlib.util
import inspect
import json
from pathlib import Path
import runpy
import sys
import unittest
import zlib


模块目录 = Path(__file__).resolve().parents[1] / "zfx"


def 函数(分类, 名称):
    return runpy.run_path(str(模块目录 / 分类 / f"{名称}.py"))[名称]


class 数据测试(unittest.TestCase):
    def test_长编号_截断_失败(self):
        转换 = 函数("类型转换", "到整数")
        for 输入, 预期 in ((9007199254740993, 9007199254740993),
                        (" 9007199254740993 ", 9007199254740993),
                        ("-9007199254740993", -9007199254740993),
                        ("2.9", 2), ("-2.9", -2), ("1e3", 1000),
                        (True, 0), ("nan", 0), (None, 0), ("无效", 0)):
            with self.subTest(输入=输入):
                self.assertEqual(转换(输入值=输入), 预期)

    def test_脚本提取的范围顺序及原文(self):
        提取 = 函数("json", "解析HTML提取JSON")
        原文 = '{ "内层": [ {"引号": "a}b"} ] }'
        网页 = '<p>{"正文":1}</p><script>const a={}; const b=' + 原文 + '; const c=[1];</script>'
        self.assertEqual(提取(网页, 返回原始片段=True), [
            ({}, "{}"), ({"内层": [{"引号": "a}b"}]}, 原文), ([1], "[1]")])
        self.assertEqual(提取(网页, 只搜_script=False)[0], {"正文": 1})
        self.assertEqual(提取('<p>{ "正文": 1 }</p>'), [{"正文": 1}])
        self.assertEqual(提取("<script>{'无效':1}; [1,];</script>"), [])

    def test_整页提取嵌套字典(self):
        提取 = 函数("html", "提取所有字典")
        第一项 = {"嵌套": [{"内容": '大括号 } 和引号 "'}]}
        网页 = '<p>' + json.dumps(第一项, ensure_ascii=False) + '</p><script>[{}, {"号":2}]</script>'
        self.assertEqual(提取(网页), [第一项, {}, {"号": 2}])
        self.assertEqual(提取('前文 {错误 后续 {"完整":1}'), [{"完整": 1}])

    def test_精准取值区分空结果和无效输入(self):
        查询 = 函数("json", "精准_键_取值")
        self.assertEqual(查询("{}", "$", "编号"), [])
        with self.assertRaises(json.JSONDecodeError):
            查询("{", "$", "编号")

    def test_写路径成功保留原引用(self):
        写入 = 函数("字典", "设置值_路径")
        原列表 = [None, {}]
        原字典 = 原列表[1]
        数据 = {"列表": 原列表}
        self.assertTrue(写入(数据, "列表.1.值", 9))
        self.assertTrue(写入(数据, "列表.0.0", 5))
        self.assertTrue(写入(数据, ["列表", 3, 77], "值"))
        self.assertIs(数据["列表"], 原列表)
        self.assertIs(数据["列表"][1], 原字典)
        self.assertEqual(原列表[:3], [[5], {"值": 9}, None])
        self.assertEqual(原列表[3][77], "值")
        self.assertTrue(写入(原字典, [5], 4, 键转字符串=False))
        self.assertEqual(原字典[5], 4)

    def test_无效路径不留下字典或列表(self):
        写入 = 函数("字典", "设置值_路径")
        for 数据, 路径 in [({}, ["a", -1]), ([], [2, -1]), ([None], [0, -1]),
                       ({"a": []}, ["a", 2, "b", -1]), ({"a": None}, ["a", "b"]),
                       ({"a": {}}, ["a", [], "b"])]:
            with self.subTest(数据=数据, 路径=路径):
                之前 = copy.deepcopy(数据)
                self.assertFalse(写入(数据, 路径, 9, 键转字符串=False))
                self.assertEqual(数据, 之前)

    def test_毫秒北京时间与本地秒(self):
        北京时间 = 函数("时间", "毫秒时间戳转北京时间")
        本机时间 = 函数("时间", "时间戳转换为时间")
        self.assertEqual(北京时间(" 1704067200999 "), "2024-01-01 08:00:00")
        self.assertEqual(北京时间(0), "1970-01-01 08:00:00")
        self.assertEqual(北京时间(-1), "1970-01-01 07:59:59")
        for 非法 in (None, True, "2.5", 1.2, 10 ** 40):
            self.assertIs(北京时间(非法), False)
        self.assertEqual(本机时间(1704067200), datetime.fromtimestamp(1704067200).strftime("%Y-%m-%d %H:%M:%S"))
        self.assertIs(本机时间("无效"), False)
        ISO = 函数("时间", "ISO格式转标准时间")
        self.assertEqual(ISO("2025-01-01T00:00:00Z"), "2025-01-01 00:00:00")
        self.assertEqual(ISO("2025-01-01T08:00:00+08:00"), "2025-01-01 08:00:00")
        self.assertIsNone(ISO("无效"))

    def test_真假值与舍入各保留原约定(self):
        self.assertTrue(函数("类型转换", "到布尔型")("False"))
        self.assertFalse(函数("类型转换", "到逻辑型")(" False "))
        self.assertTrue(函数("类型转换", "到逻辑型")("否"))
        for 数字, 偶数, 传统 in ((2.5, 2.0, 3.0), (-2.5, -2.0, -3.0)):
            self.assertEqual(函数("数学", "四舍五入")(数字), 偶数)
            self.assertEqual(函数("数学", "保留小数")(数字, 0), 传统)

    def test_按键去重_次序_缺字段_空值_不可哈希(self):
        去重 = 函数("列表", "按字段去重")
        原始 = [{"号": 2}, {"号": None}, {}, {"号": [1]}, {"号": 2}, {"号": [1]},
              {"号": {"a": 1}}, {"号": {"a": 1}}, {"号": None}, {}, "无效"]
        期望 = [原始[i] for i in (0, 1, 2, 3, 6, 9)]
        结果 = 去重(记录列表=iter(原始), 字段名="号")
        self.assertEqual(结果, 期望)
        self.assertTrue(all(a is b for a, b in zip(结果, 期望)))
        self.assertEqual(len(原始), 11)
        for 混合值 in (({1}, frozenset({1})), (frozenset({1}), {1})):
            self.assertEqual(len(去重([{"号": x} for x in 混合值], "号")), 1)
        self.assertEqual(去重([], "号"), [])
        self.assertEqual(去重(None, "号"), [])
        self.assertEqual(去重(原始, []), [])
        self.assertEqual(函数("列表", "去除重复")([{}]), [])


class 编码兼容测试(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # 载入真实分类入口，避免无关的 Windows 窗口、邮件与数据库依赖干扰数据测试。
        cls.包名 = "_zfx_155_编码"
        描述 = importlib.util.spec_from_file_location(cls.包名, 模块目录 / "编码" / "__init__.py")
        cls.包 = importlib.util.module_from_spec(描述)
        sys.modules[cls.包名] = cls.包
        cls.addClassCleanup(cls._清理测试包)
        描述.loader.exec_module(cls.包)

    @classmethod
    def _清理测试包(cls):
        for 名称 in list(sys.modules):
            if 名称 == cls.包名 or 名称.startswith(cls.包名 + "."):
                del sys.modules[名称]

    def test_三十对签名_关键字_兼容路径_脚本载入(self):
        样本 = {
            "ASCII编码": ("中", [ord("中")]), "ASCII解码": ([ord("中")], "中"),
            "Unicode编码": ("中", [ord("中")]), "Unicode解码": ([ord("中")], "中"),
            "BASE64编码": ("中", "5Lit"), "BASE64解码": ("5Lit", "中"),
            "UTF8编码": ("中", "中".encode()), "UTF8解码": ("中".encode(), "中"),
            "UTF32编码": ("中", "中".encode("utf-32")), "UTF32解码": ("中".encode("utf-32"), "中"),
            "Hex编码": ("中", "e4b8ad"), "Hex解码": ("e4b8ad", "中"),
            "URL编码": ("中", "%E4%B8%AD"), "URL解码": ("%E4%B8%AD", "中"),
            "HTML编码": ("<", "&lt;"), "HTML解码": ("&lt;", "<"),
            "CRC32": ("中", zlib.crc32("中".encode())), "Rot13编码": ("Ab中", "No中"),
            "ZFX编码": ("中", "中".encode("utf-32")[4:].hex().upper()), "ZFX解码": ("2D4E0000", "中"),
            "字符串到十六进制文本": ("中", "e4 b8 ad"), "十六进制文本到字符串": ("e4 b8 ad", "中"),
            "字符串到十六进制文本_原文备注": ("中", "e4 b8 ad(中)"),
        }
        for 算法 in ("MD5", "SHA1", "SHA256", "SHA512"):
            样本[算法 + "哈希"] = ("中", hashlib.new(算法.lower(), "中".encode()).hexdigest())
        for 标号, 词组 in (("", ("a",)), ("2", ("a", "x")), ("3", ("a", "x", "y"))):
            样本["字符串到十六进制文本_重点突出" + 标号] = (("ba", *词组), "62 \x1b[91m61\x1b[0m")
        self.assertEqual({p.stem[3:] for p in (模块目录 / "编码").glob("编码_*.py")}, set(样本))
        for 名称, (输入, 期望) in 样本.items():
            with self.subTest(名称=名称):
                旧名称 = "编码_" + 名称
                典型 = getattr(self.包, 名称)
                兼容 = getattr(importlib.import_module(self.包名 + "." + 旧名称), 旧名称)
                self.assertEqual(inspect.signature(典型), inspect.signature(兼容))
                self.assertEqual(兼容.__name__, 旧名称)
                参数 = 输入 if isinstance(输入, tuple) else (输入,)
                关键字 = dict(zip(inspect.signature(典型).parameters, 参数))
                脚本 = runpy.run_path(str(模块目录 / "编码" / (旧名称 + ".py")), run_name="__main__")
                for 入口 in (典型, 兼容, 脚本[旧名称]):
                    self.assertEqual(入口(**关键字), 期望)

    def test_空重点词终止且不覆盖其他重点(self):
        for 后缀, 参数, 预期 in (("", ("a", ""), "61"),
                              ("2", ("a", "", "a"), "\x1b[92m61\x1b[0m"),
                              ("3", ("a", "", "", "a"), "\x1b[93m61\x1b[0m")):
            self.assertEqual(getattr(self.包, "字符串到十六进制文本_重点突出" + 后缀)(*参数), 预期)
