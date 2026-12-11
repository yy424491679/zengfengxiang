"""验证基础分类导入、文本位置和系统工具的返回约定。"""

import importlib
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from zfx.文本处理 import 取出中间文本_批量


class 分类与系统测试(unittest.TestCase):
    def test_只加载使用的分类(self):
        代码 = (
            "import sys, zfx\n"
            "assert 'zfx.http' not in sys.modules\n"
            "from zfx import 时间\n"
            "assert 时间 is zfx.时间 and 'requests' not in sys.modules\n"
            "assert 时间.毫秒时间戳转北京时间(0) == '1970-01-01 08:00:00'\n"
        )
        subprocess.run(
            [sys.executable, "-S", "-c", 代码],
            cwd=Path(__file__).resolve().parents[1],
            check=True,
        )

    def test_小写转换变长时保留原文(self):
        文本 = "İ[甲]İ[乙]"
        self.assertEqual(取出中间文本_批量(文本, "[", "]", None, True), ["甲", "乙"])
        self.assertEqual(取出中间文本_批量(文本, "[", "]", -3, True), ["乙"])

    def test_系统工具拒绝时报告失败(self):
        模块 = importlib.import_module("zfx.系统.设置系统DNS")
        with patch.object(模块.platform, "system", return_value="Windows"), patch.object(
            模块.subprocess, "run", side_effect=[
                subprocess.CompletedProcess([], 0), subprocess.CompletedProcess([], 1)
            ],
        ) as 调用:
            self.assertFalse(模块.设置系统DNS("办公网络", "192.0.2.1", "192.0.2.2"))
            self.assertEqual(调用.call_count, 2)
            for 参数, 选项 in 调用.call_args_list:
                self.assertIsInstance(参数[0], list)
                self.assertFalse(选项.get("shell", False))


if __name__ == "__main__":
    unittest.main()
