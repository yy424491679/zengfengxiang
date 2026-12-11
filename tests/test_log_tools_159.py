"""验证日志输出组合、归档保留以及失败后对原文件的保护。"""

import ast
import gzip
import io
import logging
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from zfx import 日志


class 日志配合测试(unittest.TestCase):
    def test_每个公开功能可独立复制(self):
        目录 = Path(日志.__file__).parent
        for 文件 in 目录.glob("*.py"):
            if 文件.name == "__init__.py":
                continue
            with self.subTest(文件=文件.name):
                self.assertTrue(callable(getattr(日志, 文件.stem)))
                for 节点 in ast.walk(ast.parse(文件.read_bytes())):
                    if isinstance(节点, ast.ImportFrom):
                        self.assertEqual(节点.level, 0)
                        self.assertNotEqual((节点.module or "").split(".")[0], "zfx")
                    if isinstance(节点, ast.Import):
                        self.assertNotIn("zfx", [项.name.split(".")[0] for 项 in 节点.names])

    def test_捕获最近两条并定位调用方(self):
        源 = logging.Logger("捕获", logging.INFO)
        with 日志.捕获日志(源, 最多条数=2, 格式器=日志.创建JSON格式器(包含位置=True)) as 留存:
            for 数 in range(4):
                日志.记录日志(源, "编号 %d", 数, 字段={"任务": 数})
        import json
        结果 = [json.loads(行) for 行 in 留存]
        self.assertEqual([行["字段"]["任务"] for 行 in 结果], [2, 3])
        self.assertEqual(结果[-1]["位置"]["函数"], self._testMethodName)
        self.assertEqual(源.handlers, [])

    def test_捕获退出异常也卸载(self):
        源 = logging.Logger("捕获中断")
        with self.assertRaises(LookupError), 日志.捕获日志(源):
            raise LookupError("中断")
        self.assertEqual(源.handlers, [])

    def test_记录保存的异常与回调(self):
        源 = logging.Logger("转换")
        历史 = []
        源.addHandler(日志.创建回调处理器(历史.append, 级别="错误"))
        try:
            int("坏值")
        except ValueError as 异常:
            已保存 = 异常
        日志.记录异常(源, "转换 %s 失败", "列", 异常=已保存)
        self.assertIn("转换 列 失败", 历史[0])
        self.assertIn("Traceback", 历史[0])
        self.assertIn("ValueError", 历史[0])
        with self.assertRaises(RuntimeError):
            日志.记录异常(源)
        with self.assertRaises(ValueError):
            日志.记录日志(源, "无效", 级别="拼错")

    def test_限频边界分组淘汰和互斥(self):
        过滤 = 日志.创建限频过滤器(1, 最多分组=1)
        第一条 = logging.makeLogRecord({"msg": "甲"})
        第二条 = logging.makeLogRecord({"msg": "乙"})
        with patch("time.monotonic", side_effect=[10, 10.5, 11, 11, 11]):
            self.assertEqual([过滤.filter(记录) for 记录 in [第一条, 第一条, 第一条, 第二条, 第一条]],
                             [True, False, True, True, True])
        并发 = 日志.创建限频过滤器(3600)
        with ThreadPoolExecutor(max_workers=8) as 池:
            self.assertEqual(sum(池.map(并发.filter, [第一条] * 100)), 1)

    def test_缓冲关闭写出与目标级别(self):
        文本 = io.StringIO()
        目标 = logging.StreamHandler(文本)
        目标.setLevel(logging.WARNING)
        缓冲 = 日志.创建缓冲处理器(目标, 10)
        源 = logging.Logger("服务", logging.INFO)
        源.addHandler(缓冲)
        源.info("不应交付")
        源.warning("一")
        self.assertEqual(文本.getvalue(), "")
        源.error("二")
        self.assertEqual(文本.getvalue().splitlines(), ["一", "二"])
        源.warning("三")
        缓冲.close()
        self.assertEqual(文本.getvalue().splitlines(), ["一", "二", "三"])

    def test_压缩保留数量与回读(self):
        with TemporaryDirectory() as 临时:
            文件 = Path(临时) / "日期.log"
            源 = logging.Logger("gzip")
            输出 = 日志.添加文件输出(源, 文件, 每卷字节数=8192, 保留份数=2, 格式器=logging.Formatter("%(message)s"))
            try:
                日志.启用归档压缩(输出)
                for 行 in ["一", "二", "三"]:
                    源.info(行)
                    日志.手动轮转日志(输出)
                self.assertEqual(sorted(p.name for p in 文件.parent.iterdir()), ["日期.log", "日期.log.1.gz", "日期.log.2.gz"])
                self.assertEqual(gzip.decompress((文件.parent / "日期.log.2.gz").read_bytes()).decode().strip(), "二")
            finally:
                日志.关闭日志(源)

    def test_定时分卷能识别压缩档并按份数清理(self):
        with TemporaryDirectory() as 临时:
            文件 = Path(临时) / "时间.log"
            源 = logging.Logger("gzip时间")
            输出 = 日志.添加文件输出(源, 文件, 轮转周期="秒", UTC=True, 保留份数=2)
            try:
                日志.启用归档压缩(输出)
                for 时间 in (1000000000, 1000000001, 1000000002):
                    with patch("time.time", return_value=时间):
                        源.info("记录")
                        输出.rolloverAt = 时间
                        日志.手动轮转日志(输出)
                self.assertEqual(len(list(文件.parent.glob("*.gz"))), 2)
            finally:
                日志.关闭日志(源)

    def test_压缩失败当前原文仍在(self):
        with TemporaryDirectory() as 临时:
            文件 = Path(临时) / "失败.log"
            源 = logging.Logger("gzip失败")
            输出 = 日志.添加文件输出(源, 文件, 每卷字节数=8192)
            try:
                日志.启用归档压缩(输出)
                源.info("保留原件")
                with patch("shutil.copyfileobj", side_effect=OSError("磁盘已满")), self.assertRaises(OSError):
                    日志.手动轮转日志(输出)
                self.assertIn("保留原件", 文件.read_text(encoding="utf-8"))
                self.assertEqual(list(文件.parent.iterdir()), [文件])
            finally:
                日志.关闭日志(源)
