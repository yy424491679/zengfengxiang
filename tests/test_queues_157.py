"""验证中文队列接口在原生线程队列和进程队列下的语义。"""

import multiprocessing
import unittest
from concurrent.futures import ThreadPoolExecutor
from queue import Empty, Full, Queue
from threading import Event
from unittest.mock import Mock

from zfx.多线程.队列_尝试取出 import 队列_尝试取出
from zfx.多线程.队列_尝试放入 import 队列_尝试放入


def _子进程接收并回传(输入, 输出):
    try:
        for _ in range(2):
            取到, 内容 = 队列_尝试取出(输入, 超时秒数=8)
            if not 队列_尝试放入(输出, (取到, 内容), 超时秒数=5):
                raise RuntimeError("回传消息的队列已满")
    finally:
        输出.close()
        输出.join_thread()


class 中文队列测试(unittest.TestCase):
    def test_线程队列空值_空队列_容量上限(self):
        信箱 = Queue(maxsize=1)
        self.assertEqual(队列_尝试取出(信箱), (False, None))
        for 值 in (None, False, 0, "", {}):
            with self.subTest(值=值):
                self.assertIs(队列_尝试放入(信箱, 值), True)
                self.assertIs(队列_尝试放入(信箱, "额外消息"), False)
                取到, 消息 = 队列_尝试取出(信箱, 超时秒数=0)
                self.assertTrue(取到)
                self.assertIs(消息, 值)
                self.assertEqual(队列_尝试取出(信箱), (False, None))

    def test_限时等待仍空或仍满(self):
        信箱 = Queue(maxsize=1)
        self.assertEqual(队列_尝试取出(信箱, 超时秒数=0.01), (False, None))
        self.assertTrue(队列_尝试放入(信箱, "旧消息", 0.01))
        self.assertFalse(队列_尝试放入(信箱, "新消息", 0.01))
        self.assertEqual(队列_尝试取出(信箱), (True, "旧消息"))
        self.assertEqual(队列_尝试取出(信箱), (False, None))

    def test_等待期间写入数据或腾出空位(self):
        for 等待时间 in (2, None):
            with self.subTest(等待时间=等待时间):
                已开始 = Event()

                class 可观察队列(Queue):
                    def get(self, *args, **kwargs):
                        已开始.set()
                        return super().get(*args, **kwargs)

                    def put(self, *args, **kwargs):
                        已开始.set()
                        return super().put(*args, **kwargs)

                信箱 = 可观察队列(maxsize=1)
                with ThreadPoolExecutor(max_workers=1) as 池:
                    读取 = 池.submit(队列_尝试取出, 信箱, 等待时间)
                    try:
                        self.assertTrue(已开始.wait(1))
                        self.assertFalse(读取.done())
                    finally:
                        信箱.put_nowait(None)
                    self.assertEqual(读取.result(1), (True, None))

                    信箱.put_nowait("先来的")
                    已开始.clear()
                    写入 = 池.submit(队列_尝试放入, 信箱, "后来的", 等待时间)
                    try:
                        self.assertTrue(已开始.wait(1))
                        self.assertFalse(写入.done())
                    finally:
                        self.assertEqual(信箱.get_nowait(), "先来的")
                    self.assertTrue(写入.result(1))
                    self.assertEqual(队列_尝试取出(信箱), (True, "后来的"))

    def test_零秒不阻塞_其他值传递给底层(self):
        底层 = Mock(spec=Queue)
        for 等待时间, 参数 in [(0, {"block": False}), (0.25, {"timeout": 0.25}),
                         (None, {"timeout": None})]:
            with self.subTest(等待时间=等待时间):
                底层.get.return_value = None
                self.assertEqual(队列_尝试取出(底层, 等待时间), (True, None))
                底层.get.assert_called_with(**参数)
                self.assertTrue(队列_尝试放入(底层, "数据", 等待时间))
                底层.put.assert_called_with("数据", **参数)

    def test_错误参数不会改变队列(self):
        信箱 = Queue(maxsize=1)
        for 值, 异常 in [(-0.1, ValueError), (float("inf"), ValueError),
                     (float("nan"), ValueError), ("1", TypeError), (True, TypeError)]:
            with self.subTest(值=值):
                with self.assertRaises(异常):
                    队列_尝试放入(信箱, "坏请求", 值)
                with self.assertRaises(异常):
                    队列_尝试取出(信箱, 值)
                self.assertEqual(队列_尝试取出(信箱), (False, None))
        with self.assertRaises(AttributeError):
            队列_尝试放入(object(), None)
        with self.assertRaises(AttributeError):
            队列_尝试取出(object())

    def test_底层连接错误保留(self):
        底层 = Mock(spec=Queue)
        for 异常 in (OSError("连接关闭"), EOFError("管道断开"), ValueError("已关闭")):
            with self.subTest(异常=type(异常)):
                底层.get.side_effect = 异常
                底层.put.side_effect = 异常
                with self.assertRaises(type(异常)) as 捕获:
                    队列_尝试取出(底层)
                self.assertIs(捕获.exception, 异常)
                with self.assertRaises(type(异常)) as 捕获:
                    队列_尝试放入(底层, "消息")
                self.assertIs(捕获.exception, 异常)
        底层.get.side_effect = Empty
        底层.put.side_effect = Full
        self.assertEqual(队列_尝试取出(底层), (False, None))
        self.assertFalse(队列_尝试放入(底层, 123))

    def test_进程队列容量_正数超时_关闭异常(self):
        信箱 = multiprocessing.get_context("spawn").Queue(maxsize=1)
        try:
            self.assertEqual(队列_尝试取出(信箱, 0.01), (False, None))
            self.assertTrue(队列_尝试放入(信箱, None))
            self.assertFalse(队列_尝试放入(信箱, "多出来的", 0.01))
            # Queue 的后台线程可能尚未把数据写入管道，给它留出投递时间。
            self.assertEqual(队列_尝试取出(信箱, 3), (True, None))
            self.assertEqual(队列_尝试取出(信箱), (False, None))
        finally:
            信箱.close()
            信箱.join_thread()
        with self.assertRaises((OSError, ValueError)):
            队列_尝试取出(信箱)
        with self.assertRaises((OSError, ValueError)):
            队列_尝试放入(信箱, None)

    def test_真实子进程收发普通值与_None(self):
        上下文 = multiprocessing.get_context("spawn")
        输入, 输出 = 上下文.Queue(2), 上下文.Queue(2)
        子进程 = 上下文.Process(target=_子进程接收并回传, args=(输入, 输出))
        子进程.start()
        try:
            for 内容 in ("日报", None):
                self.assertTrue(队列_尝试放入(输入, 内容, 3))
            # 在 join 子进程前读完其发送的数据。
            self.assertEqual(队列_尝试取出(输出, 10), (True, (True, "日报")))
            self.assertEqual(队列_尝试取出(输出, 10), (True, (True, None)))
            子进程.join(8)
            self.assertEqual(子进程.exitcode, 0)
            self.assertEqual(队列_尝试取出(输出), (False, None))
        finally:
            if 子进程.is_alive():
                子进程.terminate()
                子进程.join(5)
            子进程.close()
            for 信箱 in (输入, 输出):
                信箱.close()
                信箱.join_thread()
