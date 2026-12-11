"""验证日志格式器、读取边界和不同输出端的隔离。"""

import json
import logging
import math
import sys
import tempfile
import time
import unittest
from pathlib import Path
from queue import Queue

from zfx import 日志

from zfx.日志.创建JSON格式器 import 创建JSON格式器
from zfx.日志.创建文本格式器 import 创建文本格式器
from zfx.日志.创建级别过滤器 import 创建级别过滤器
from zfx.日志.创建脱敏格式器 import 创建脱敏格式器
from zfx.日志.读取日志末尾 import 读取日志末尾
from zfx.日志.逐行读取JSON日志 import 逐行读取JSON日志


class 日志格式和读取测试(unittest.TestCase):
    def test_队列转发到文本及脱敏JSON文件(self):
        信箱 = Queue()
        接收端 = 日志.创建记录器("格式集成测试", 控制台=False)
        try:
            with tempfile.TemporaryDirectory() as 目录:
                明细 = Path(目录) / "明细.jsonl"
                普通 = Path(目录) / "普通.log"
                结构 = 日志.创建JSON格式器(包含位置=True)
                遮盖 = 日志.创建脱敏格式器("内部编号", 基础格式器=结构, JSON模式=True, 替换为='掩码"')
                日志.添加文件输出(接收端, 明细, 格式器=遮盖)
                日志.添加文件输出(接收端, 普通, 格式器=日志.创建文本格式器("%(levelname)s %(message)s"))
                路径 = Path("收件") / "内部编号"
                字段 = {"明细": [路径, {"值": float("inf"), "标签": "内部编号", "备注": "\udcff"}]}
                with 日志.启动日志监听(信箱, 接收端):
                    发送端 = 日志.创建队列记录器("采集进程", 信箱)
                    try:
                        raise ValueError("内部编号失效")
                    except ValueError:
                        发送端.exception("操作 %d 失败", 3, extra=字段)
                日志.关闭日志(接收端)
                [(行号, 内容)] = list(日志.逐行读取JSON日志(明细))
                self.assertEqual(行号, 1)
                self.assertEqual(内容["消息"], "操作 3 失败")
                self.assertEqual(内容["记录器"], "采集进程")
                self.assertIn("ValueError", 内容["异常"])
                self.assertNotIn("内部编号", 明细.read_text(encoding="utf-8"))
                self.assertEqual(内容["字段"]["明细"], [str(路径).replace("内部编号", '掩码"'),
                                                 {"值": "inf", "标签": '掩码"', "备注": "\udcff"}])
                self.assertIn("ValueError: 内部编号失效", 普通.read_text(encoding="utf-8"))
        finally:
            日志.关闭日志(接收端)

    def test_文本字段和UTC(self):
        格式 = 创建文本格式器("%(asctime)s %(业务)s %(message)s", 时间格式="%H:%M", 使用UTC=True, 默认字段={"业务": "默认"})
        记录 = logging.makeLogRecord({"created": 0, "msg": "读 %d 行", "args": (2,)})
        self.assertEqual(格式.format(记录), "00:00 默认 读 2 行")
        self.assertIs(格式.converter, time.gmtime)
        记录.业务 = "订单"
        self.assertIn("订单", 格式.format(记录))

    def test_JSON结构和不可直接编码的值(self):
        循环 = []
        循环.append(循环)
        记录 = logging.makeLogRecord({"msg": "合计\n%d", "args": (3,), "字段甲": 循环, "空": None,
                                     "数": math.nan, "路径": Path("任务"), "stack_info": "第一行\n第二行"})
        格式 = 创建JSON格式器(包含位置=True, 包含运行信息=True)
        try:
            raise ValueError("示例异常")
        except ValueError:
            记录.exc_info = sys.exc_info()
            文本 = 格式.format(记录)
        self.assertEqual(len(文本.splitlines()), 1)
        数据 = json.loads(文本)
        self.assertEqual(数据["字段"], {"字段甲": ["[循环引用]"], "空": None, "数": "nan", "路径": "任务"})
        self.assertEqual(数据["消息"], "合计\n3")
        self.assertIn("ValueError: 示例异常", 数据["异常"])
        self.assertIn("第一行\n", 数据["堆栈"])
        self.assertTrue(数据["时间"].endswith("+00:00"))
        self.assertEqual(数据["进程号"], 记录.process)
        self.assertIsNone(记录.exc_text)

    def test_脱敏包含异常且其他输出仍有原值(self):
        记录 = logging.makeLogRecord({"msg": "用户 %s", "args": ("演示用户",), "编号": "演示用户"})
        真实格式 = 创建JSON格式器()
        遮盖 = 创建脱敏格式器(["演示", "演示用户"], 替换为='***"\\', JSON模式=True, 基础格式器=真实格式)
        try:
            raise ValueError("演示用户")
        except ValueError:
            记录.exc_info = sys.exc_info()
            内容 = json.loads(遮盖.format(记录))
            self.assertNotIn("演示用户", 内容["异常"])
            self.assertIn("演示用户", 真实格式.format(记录))
        self.assertEqual(内容["消息"], '用户 ***"\\')
        self.assertEqual(内容["字段"]["编号"], '***"\\')
        self.assertIsNone(记录.exc_text)
        self.assertEqual(记录.args, ("演示用户",))

    def test_字面值和范围过滤(self):
        记录 = logging.makeLogRecord({"msg": "ab.a", "levelno": 20})
        self.assertEqual(创建脱敏格式器([".", "ab"]).format(记录), "******a")
        self.assertTrue(创建级别过滤器(20, "信息").filter(记录))
        self.assertFalse(创建级别过滤器("调试", 19).filter(记录))
        for 配置 in [("未知", None), (30, 10), (False, 10)]:
            with self.subTest(配置=配置), self.assertRaises(ValueError):
                创建级别过滤器(*配置)
        with self.assertRaises(ValueError):
            创建脱敏格式器(["a", ""])

    def test_混合换行大文件和块边界(self):
        with tempfile.TemporaryDirectory() as 目录:
            路径 = Path(目录) / "服务.log"
            # 让反向读取的两个块恰好切开 CRLF。
            数据 = b"skip\r" + b"\n" + b"a" * 65532 + b"\rb\n"
            路径.write_bytes(数据)
            for 个数 in (1, 2, 3, 9):
                with self.subTest(个数=个数):
                    self.assertEqual(读取日志末尾(路径, 个数), 数据.decode().splitlines()[-个数:])
            for 编码 in ("utf-8-sig", "utf-16", "gbk"):
                样本 = ["", "\n", "\r", "一\r\n\r二\r", "一\n二", "一\n\n"]
                if 编码 != "gbk":
                    样本.append("一\n二\u2028三")
                for 文本 in 样本:
                    路径.write_bytes(文本.encode(编码))
                    for 个数 in (0, 1, 2, 50):
                        with self.subTest(编码=编码, 文本=文本, 个数=个数):
                            with 路径.open(encoding=编码) as 文件:
                                预期 = [行.removesuffix("\n") for 行 in 文件]
                            self.assertEqual(读取日志末尾(路径, 个数, 编码=编码), 预期[-个数:] if 个数 else [])

    def test_JSON文件坏行编号和单行异常(self):
        with tempfile.TemporaryDirectory() as 目录:
            路径 = Path(目录) / "记录.jsonl"
            路径.write_bytes('\n{"消息":"中文"}\r\n\n坏行\n[3]\n{"值":NaN}\n{}\n'.encode("utf-8-sig"))
            迭代 = 逐行读取JSON日志(路径)
            self.assertEqual(next(迭代), (2, {"消息": "中文"}))
            with self.assertRaisesRegex(ValueError, "第 4 行"):
                next(迭代)
            self.assertEqual(list(逐行读取JSON日志(路径, 跳过坏行=True)), [(2, {"消息": "中文"}), (7, {})])
            with self.assertRaises(FileNotFoundError):
                list(逐行读取JSON日志(路径.with_name("无文件")))

