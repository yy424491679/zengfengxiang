"""检查源码示例、编辑器声明和调试打印的旧导入路径。"""

import ast
import io
import re
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import zfx


class 公开接口标准测试(unittest.TestCase):
    def test_逐文件检查函数说明和六组示例(self):
        根目录 = Path(zfx.__file__).parent
        for 文件 in 根目录.rglob("*.py"):
            with self.subTest(文件=文件.relative_to(根目录)):
                源码 = 文件.read_text(encoding="utf-8-sig")
                语法树 = ast.parse(源码, filename=str(文件))
                函数列表 = [节点 for 节点 in 语法树.body if isinstance(节点, ast.FunctionDef)]
                if 文件.name == "__init__.py" or not 函数列表:
                    continue
                self.assertEqual(len(函数列表), 1)
                函数 = 函数列表[0]
                self.assertRegex(ast.get_docstring(函数) or "", r"功能说明:\s*\S")
                文档 = ast.get_docstring(函数) or ""
                self.assertRegex(文档, r"(?m)^(Returns|Yields):\n    \S")
                参数 = 函数.args
                形参 = [项.arg for 项 in (*参数.posonlyargs, *参数.args)]
                if 参数.vararg:
                    形参.append(参数.vararg.arg)
                形参.extend(项.arg for 项 in 参数.kwonlyargs)
                if 参数.kwarg:
                    形参.append(参数.kwarg.arg)
                参数段 = re.search(r"(?m)^Args:\n((?:(?:    .*|)\n)+)", 文档 + "\n")
                条目 = re.findall(r"(?m)^    \**(\w+) \(.+?\): \S", 参数段[1]) if 参数段 else []
                self.assertEqual(条目, 形参, "Args 中每个参数都需要类型和中文解释，并与签名顺序一致")
                self.assertNotRegex(源码, r"新手提示\s*[:：]")
                入口 = 语法树.body[-1]
                self.assertIsInstance(入口, ast.If)
                self.assertEqual(ast.unparse(入口.test), "__name__ == '__main__'")
                示例 = "\n".join(源码.splitlines()[入口.lineno:入口.end_lineno])
                for 序号 in range(1, 7):
                    self.assertRegex(示例, rf"示例\s*{序号}(?!\d)")
                调用 = [
                    节点 for 节点 in ast.walk(入口)
                    if isinstance(节点, ast.Call)
                    and 函数.name in (getattr(节点.func, "id", None), getattr(节点.func, "attr", None))
                ]
                self.assertGreaterEqual(len(调用), 6)

    def test_编辑器能看到全部分类(self):
        根目录 = Path(zfx.__file__).parent
        self.assertTrue((根目录 / "py.typed").is_file())
        for 路径 in (根目录, 根目录 / "窗口"):
            存根 = ast.parse((路径 / "__init__.pyi").read_bytes())
            声明 = {项.asname for 节点 in 存根.body if isinstance(节点, ast.ImportFrom) for 项 in 节点.names}
            分类 = {目录.name for 目录 in 路径.iterdir() if (目录 / "__init__.py").is_file()}
            self.assertEqual(声明, 分类)
        self.assertTrue(callable(zfx.窗口.按钮.添加))

    def test_分类入口按文件树名称排序(self):
        for 文件 in Path(zfx.__file__).parent.rglob("__init__.py"):
            with self.subTest(文件=文件):
                入口 = ast.parse(文件.read_bytes())
                顺序 = []
                for 导入 in 入口.body:
                    if not isinstance(导入, ast.ImportFrom) or 导入.level != 1:
                        continue
                    for 项 in 导入.names:
                        名称 = 导入.module or 项.name
                        文件名 = tuple(
                            int(段) if 段.isdigit() else 段.casefold()
                            for 段 in re.split(r"(\d+)", 名称)
                        )
                        顺序.append((not (文件.parent / 名称).is_dir(), 文件名))
                self.assertEqual(顺序, sorted(顺序))

    def test_调试打印的新旧入口共用开关(self):
        from zfx.打印 import zprint, 打印_调试_强制打印

        输出 = io.StringIO()
        原状态 = zprint._enabled
        try:
            with redirect_stdout(输出):
                zfx.打印.打印_调试_关闭()
                zprint.打印_调试_普通打印("隐藏")
                打印_调试_强制打印("重要")
                zprint.打印_调试_开启()
                zfx.打印.打印_调试_普通打印("恢复")
        finally:
            zprint._enabled = 原状态
        self.assertEqual(输出.getvalue().splitlines(), ["重要", "恢复"])
