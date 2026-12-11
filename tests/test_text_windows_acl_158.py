"""验证 Windows DACL 在暂存文件写入之前以及原子替换之后保持一致。"""

import base64
import importlib
import os
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from zfx.文件._原子文本 import 原子文本写入


@unittest.skipUnless(os.name == "nt", "Windows DACL 专用")
class 暂存文件权限测试(unittest.TestCase):
    def setUp(self):
        临时 = TemporaryDirectory()
        self.addCleanup(临时.cleanup)
        self.目录 = Path(临时.name)
        self.源 = self.目录 / "原清单.txt"
        self.源.write_bytes(b"old")

    def 权限(self, 路径, 操作=""):
        脚本 = """
$ErrorActionPreference = "Stop"
$p = $env:ZFX_ACL_TEST_FILE
$acl = [System.IO.File]::GetAccessControl($p)
""" + 操作 + """
$acl = [System.IO.File]::GetAccessControl($p)
$acl.GetSecurityDescriptorSddlForm([System.Security.AccessControl.AccessControlSections]::Access)
"""
        结果 = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-EncodedCommand",
             base64.b64encode(脚本.encode("utf-16-le")).decode("ascii")],
            env={**os.environ, "ZFX_ACL_TEST_FILE": str(路径)},
            capture_output=True, timeout=20,
        )
        self.assertEqual(结果.returncode, 0, 结果.stderr.decode("utf-8", errors="replace"))
        return 结果.stdout.decode("ascii").strip()

    def test_关闭继承并添加显式规则(self):
        权限 = self.权限(self.源, """
$acl.SetAccessRuleProtection($true, $true)
$sid = [System.Security.Principal.SecurityIdentifier]::new("S-1-5-32-545")
$rule = [System.Security.AccessControl.FileSystemAccessRule]::new($sid, "ReadAttributes", "Allow")
$acl.AddAccessRule($rule)
[System.IO.File]::SetAccessControl($p, $acl)
""")
        self.assertTrue(权限.startswith("D:P"), 权限)
        with 原子文本写入(self.源, "utf-8", 换行="") as 输出:
            self.assertEqual(self.权限(输出.name), 权限)
            输出.write("one\ntwo")
        self.assertEqual(self.源.read_bytes(), b"one\ntwo")
        self.assertEqual(self.权限(self.源), 权限)

    def test_保留继承和显式规则(self):
        权限 = self.权限(self.源, """
$acl.SetAccessRuleProtection($false, $true)
$sid = [System.Security.Principal.SecurityIdentifier]::new("S-1-5-32-545")
$rule = [System.Security.AccessControl.FileSystemAccessRule]::new($sid, "ReadAttributes", "Allow")
$acl.AddAccessRule($rule)
[System.IO.File]::SetAccessControl($p, $acl)
""")
        self.assertFalse(权限.startswith("D:P"), 权限)
        with 原子文本写入(self.源, "utf-8") as 输出:
            输出.write("new")
        self.assertEqual(self.权限(self.源), 权限)

    def test_权限复制失败不进入写入且不留暂存(self):
        模块 = importlib.import_module("zfx.文件._原子文本")
        with patch.object(模块, "复制Windows访问权限", side_effect=PermissionError("模拟复制失败")):
            with self.assertRaises(PermissionError):
                with 原子文本写入(self.源, "utf-8") as 输出:
                    self.fail("权限尚未复制时不得写入")
        self.assertEqual(self.源.read_bytes(), b"old")
        self.assertEqual(list(self.目录.iterdir()), [self.源])


if __name__ == "__main__":
    unittest.main()
