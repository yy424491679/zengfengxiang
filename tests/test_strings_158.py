"""验证文本实用函数、独立文件执行及分类之间的调用边界。"""
import ast
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import zfx
from zfx import 文本


class 字符串常用功能(unittest.TestCase):
    def test_模板格式和缺失字段(self):
        self.assertEqual(文本.填充模板("{{单}} {金额:.2f} {数:03d}", {"金额": 2}, 保留缺失字段=True),
                         "{单} 2.00 {数:03d}")
        with self.assertRaises(KeyError):
            文本.填充模板("{姓名}", {})
        for 模板 in ("{人.姓名}", "{人[0]}", "{人!r}", "{数:{宽度}}", "{}"):
            with self.assertRaises(ValueError):
                文本.填充模板(模板, {"人": "甲", "数": 8, "宽度": 4})

    def test_统计和行差异(self):
        self.assertEqual(文本.统计文本("甲\r\n \n🙂"), {
            "字符数": 6, "非空白字符数": 2, "行数": 3, "非空行数": 2, "UTF8字节数": 11})
        self.assertEqual(文本.比较文本行("甲\r\n乙\n", "甲\n乙"), "")
        self.assertEqual(文本.比较文本行("甲\n乙", "甲\n丙", 上下文行数=0).splitlines()[-2:], ["-乙", "+丙"])

    def test_UTF8分段组合及超限(self):
        内容 = "a中🙂\r\n有e\u0301"
        for 预算 in (4, 5, 6, 16):
            段 = 文本.按UTF8字节分段(内容, 预算)
            self.assertEqual("".join(段), 内容)
            self.assertTrue(all(0 < len(项.encode()) <= 预算 for 项 in 段))
        with self.assertRaises(ValueError):
            文本.按UTF8字节分段("a🙂", 3)

    def test_提取数值邮箱和链接(self):
        self.assertEqual(文本.提取数值("0001；-.5；1.20E-2,+3"), ["0001", "-.5", "1.20E-2", "+3"])
        self.assertEqual(文本.提取邮箱地址("来信 a.b+news@example.org，a.b+news@example.org.", 去重=True),
                         ["a.b+news@example.org"])
        self.assertEqual(文本.提取邮箱地址("a..b@example.org、a@-bad.host"), [])
        self.assertEqual(文本.提取网址("(https://example.org/a(b))，http://[::1]:888/a. https://x:99999/a"),
                         ["https://example.org/a(b)", "http://[::1]:888/a"])
        self.assertEqual(文本.提取网址("https://example.org/" + ")" * 12000), ["https://example.org/"])

    def test_相似度稳定且保留原文(self):
        self.assertEqual(文本.查找相似文本("Straße", ["STRASSE", "误", "STRASSE"], 忽略大小写=True),
                         [("STRASSE", 1.0)])
        self.assertEqual([名 for 名, _ in 文本.查找相似文本("ab", ["ax", "bx"], 最低相似度=0)],
                         ["ax", "bx"])


class 分类独立性测试(unittest.TestCase):
    def test_新版文本模块仅导入标准库(self):
        目录 = Path(文本.__file__).parent
        for 文件 in 目录.glob("*.py"):
            if 文件.name == "__init__.py":
                continue
            with self.subTest(文件=文件.name):
                for 节点 in ast.walk(ast.parse(文件.read_bytes())):
                    if isinstance(节点, ast.Import):
                        名称 = [项.name for 项 in 节点.names]
                    elif isinstance(节点, ast.ImportFrom):
                        self.assertEqual(节点.level, 0)
                        名称 = [节点.module]
                    else:
                        continue
                    self.assertTrue(all(名.split(".")[0] in sys.stdlib_module_names for 名 in 名称), 名称)

    def test_本版公开函数不导入同分类其他功能文件(self):
        包 = Path(zfx.__file__).parent
        for 分类 in ("文本", "文本文件", "mysql", "mysqlx", "http", "网页协议"):
            目录 = 包 / 分类
            同类 = {项.stem for 项 in 目录.glob("*.py") if 项.name != "__init__.py"}
            for 名 in 同类:
                文件 = 目录 / (名 + ".py")
                with self.subTest(文件=文件):
                    for 导入 in ast.walk(ast.parse(文件.read_bytes())):
                        if isinstance(导入, ast.ImportFrom):
                            self.assertNotEqual(导入.level, 1, "功能文件不可依赖本分类的其他文件")
                            if 导入.level:
                                continue
                            路径 = [导入.module] if 导入.module else []
                            if 导入.module == "zfx":
                                self.assertNotIn(分类, [项.name for 项 in 导入.names])
                        elif isinstance(导入, ast.Import):
                            路径 = [项.name for 项 in 导入.names]
                        else:
                            continue
                        for 模块 in 路径:
                            self.assertNotIn(模块.split(".")[0], 同类)
                            self.assertFalse(模块 == f"zfx.{分类}" or 模块.startswith(f"zfx.{分类}."))

    def test_每份新文本脚本单独拷走仍可执行(self):
        目录 = Path(文本.__file__).parent
        with TemporaryDirectory() as 临时:
            for 文件 in 目录.glob("*.py"):
                if 文件.name.startswith("_"):
                    continue
                with self.subTest(文件=文件.name):
                    样本 = Path(临时) / "独立示例.py"
                    shutil.copyfile(文件, 样本)
                    结果 = subprocess.run([sys.executable, "-I", "-S", "-B", "-X", "utf8", str(样本)],
                                        cwd=临时, env={**os.environ, "PYTHONPATH": ""},
                                        capture_output=True, timeout=12)
                    self.assertEqual(结果.returncode, 0, 结果.stderr.decode("utf-8", errors="replace"))
