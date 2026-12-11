"""验证日志输出在重复配置、轮转、异常和并发初始化时的行为。"""

import io
import logging
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock
from uuid import uuid4

from zfx.日志 import 创建记录器, 关闭日志, 刷新日志, 添加控制台输出, 添加文件输出, 设置日志级别


class 日志生命周期测试(unittest.TestCase):
    def setUp(self):
        self.临时 = TemporaryDirectory()
        self.addCleanup(self.临时.cleanup)
        self.目录 = Path(self.临时.name)
        self.名称 = "zfx.tests." + uuid4().hex
        self.记录器 = logging.getLogger(self.名称)
        self.addCleanup(关闭日志, self.记录器)

    def test_同配置并发创建与写入(self):
        路径 = self.目录 / "记录" / "任务.log"
        汇合 = threading.Barrier(8)

        def 工作(编号):
            汇合.wait(timeout=10)
            记录器 = 创建记录器(self.名称, 控制台=False, 文件路径=路径)
            记录器.info("任务号=%s", 编号)
            return 记录器

        with ThreadPoolExecutor(max_workers=8) as 池:
            结果 = list(池.map(工作, range(8)))
        self.assertTrue(all(项 is self.记录器 for 项 in 结果))
        self.assertEqual(len(self.记录器.handlers), 1)
        行 = 路径.read_text(encoding="utf-8").splitlines()
        self.assertEqual(sorted(项.split("任务号=")[1] for 项 in 行), list("01234567"))
        self.assertIs(添加文件输出(self.记录器, 路径, 编码="utf8"), self.记录器.handlers[0])

    def test_冲突提示且原配置仍可写(self):
        路径 = self.目录 / "原始.log"
        记录器 = 创建记录器(self.名称, 控制台=False, 文件路径=路径)
        with self.assertRaises(ValueError):
            创建记录器(self.名称, 文件路径=self.目录 / "别处.log")
        with self.assertRaises(ValueError):
            添加文件输出(记录器, 路径, 每卷字节数=1000)
        记录器.warning("还在原文件")
        self.assertFalse((self.目录 / "别处.log").exists())
        self.assertIn("还在原文件", 路径.read_text(encoding="utf-8"))

    def test_分别配置控制台和文件级别(self):
        屏幕 = io.StringIO()
        路径 = self.目录 / "错误.log"
        with redirect_stderr(屏幕):
            记录器 = 创建记录器(self.名称, 级别="debug")
            self.assertIs(添加控制台输出(记录器), 记录器.handlers[0])
            文件 = 添加文件输出(记录器, 路径, 级别="严重", 格式器=logging.Formatter("%(message)s"))
            设置日志级别(文件, "错误")
            记录器.debug("详细")
            记录器.error("失败")
        self.assertIn("详细", 屏幕.getvalue())
        self.assertEqual(路径.read_text(encoding="utf-8"), "失败\n")

    def test_手工实例化的记录器也能立即改变筛选级别(self):
        记录器 = logging.Logger("未注册", logging.ERROR)
        self.assertFalse(记录器.isEnabledFor(logging.INFO))
        设置日志级别(记录器, "信息")
        self.assertTrue(记录器.isEnabledFor(logging.INFO))
        设置日志级别(记录器, "严重")
        self.assertFalse(记录器.isEnabledFor(logging.INFO))

    def test_安静模式不会触发标准库兜底输出(self):
        with redirect_stderr(io.StringIO()) as 屏幕:
            记录器 = 创建记录器(self.名称, 控制台=False)
            记录器.error("此时没有输出")
            self.assertEqual(屏幕.getvalue(), "")

    def test_大小轮转保留两份并且关闭后可移动(self):
        路径 = self.目录 / "任务.log"
        记录器 = 创建记录器(self.名称, 控制台=False, 文件路径=路径, 每卷字节数=80, 保留份数=2)
        for 编号 in range(30):
            记录器.info("第 %s 页结束", 编号)
        self.assertEqual(sorted(项.name for 项 in self.目录.iterdir()), ["任务.log", "任务.log.1", "任务.log.2"])
        self.assertIn("29", 路径.read_text(encoding="utf-8"))
        self.assertEqual(关闭日志(记录器), 1)
        self.assertEqual(关闭日志(记录器), 0)
        路径.rename(self.目录 / "归档.log")
        创建记录器(self.名称, 控制台=False, 文件路径=路径).info("重新启动")
        self.assertIn("重新启动", 路径.read_text(encoding="utf-8"))
        self.assertNotIn("重新启动", (self.目录 / "归档.log").read_text(encoding="utf-8"))

    def test_按时间轮转并按份数删除旧文件(self):
        路径 = self.目录 / "作业.log"
        记录器 = 创建记录器(self.名称, 控制台=False)
        输出 = 添加文件输出(记录器, 路径, 轮转周期="秒", UTC=True, 保留份数=1)
        self.assertIsInstance(输出, TimedRotatingFileHandler)
        self.assertTrue(输出.utc)
        记录器.info("准备")
        # 将截止时间设到过去，使用确定的时间戳产生两个不同的归档名。
        for 时刻 in (1_700_000_000, 1_700_000_010):
            输出.rolloverAt = 时刻
            记录器.info("轮次 %d", 时刻)
        self.assertEqual(len(list(self.目录.glob("作业.log.*"))), 1)
        self.assertIn("1700000010", 路径.read_text(encoding="utf-8"))

    def test_刷新但不关闭调用者输出(self):
        文本 = io.StringIO()
        自有 = logging.StreamHandler(文本)
        自有.flush = Mock(wraps=自有.flush)
        self.记录器.addHandler(自有)
        self.addCleanup(self.记录器.removeHandler, 自有)
        添加文件输出(self.记录器, self.目录 / "程序.log")
        self.assertEqual(刷新日志(self.记录器), 2)
        自有.flush.assert_called_once_with()
        self.assertEqual(关闭日志(self.记录器), 1)
        self.assertEqual(self.记录器.handlers, [自有])
        self.记录器.error("继续工作")
        self.assertIn("继续工作", 文本.getvalue())

    def test_非法设置不会动根记录器或创建任何文件(self):
        根 = logging.getLogger()
        状态 = (根.level, tuple(根.handlers))
        with self.assertRaises(ValueError):
            创建记录器("root")
        with self.assertRaises(ValueError):
            设置日志级别(根, "ERROR")
        for 参数 in ({"轮转周期": "未知"}, {"轮转周期": "天", "每卷字节数": 12},
                   {"每卷字节数": 100, "保留份数": 0}, {"周期间隔": 0}):
            with self.subTest(参数=参数), self.assertRaises(ValueError):
                添加文件输出(self.记录器, self.目录 / "应不存在.log", **参数)
        self.assertEqual((根.level, tuple(根.handlers)), 状态)
        self.assertEqual(list(self.目录.iterdir()), [])

    def test_文件打开失败后可更正配置重试(self):
        with self.assertRaises(OSError):
            创建记录器(self.名称, 文件路径=self.目录)
        self.assertEqual(self.记录器.handlers, [])
        记录器 = 创建记录器(self.名称, 控制台=False, 文件路径=self.目录 / "可写.log")
        self.assertEqual(len(记录器.handlers), 1)
