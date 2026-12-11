"""多线程入口的离线回归，所有受控的等待均设置时限。"""

import importlib
import queue
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
from unittest.mock import Mock, patch

from zfx.多线程.创建信号量 import 创建信号量
from zfx.多线程.创建停止事件 import 创建停止事件
from zfx.多线程.创建线程池 import 创建线程池
from zfx.多线程.创建线程本地存储 import 创建线程本地存储
from zfx.多线程.创建线程锁 import 创建线程锁
from zfx.多线程.创建线程队列 import 创建线程队列
from zfx.多线程.取当前线程名称 import 取当前线程名称
from zfx.多线程.启动线程 import 启动线程
from zfx.多线程.安全打印 import 安全打印
from zfx.多线程.延时执行 import 延时执行
from zfx.多线程.等待线程结束 import 等待线程结束
from zfx.多线程.等待多个线程结束 import 等待多个线程结束
from zfx.多线程.线程是否运行 import 线程是否运行
from zfx.多线程.限并发执行任务 import 限并发执行任务


class 线程池与同步测试(unittest.TestCase):
    def test_线程池可复用_退出后回收(self):
        with 创建线程池(1, "月报") as 池:
            self.assertIsInstance(池, ThreadPoolExecutor)
            工作者 = 池.submit(threading.current_thread).result(timeout=3)
            self.assertTrue(线程是否运行(工作者))
            self.assertIs(工作者, 池.submit(threading.current_thread).result(timeout=3))
            self.assertTrue(池.submit(取当前线程名称).result(timeout=3).startswith("月报"))
            with self.assertRaises(ZeroDivisionError):
                池.submit(int.__floordiv__, 1, 0).result(timeout=3)
            self.assertEqual(池.submit(pow, 2, 3).result(timeout=3), 8)
        self.assertFalse(线程是否运行(工作者))
        with self.assertRaises(RuntimeError):
            池.submit(str, 1)

    def test_各线程初始化恰好一次_参数不会被外部列表替换(self):
        局部 = threading.local()
        已初始化 = queue.Queue()
        同时工作 = threading.Barrier(2, timeout=3)

        def 初始化(批次):
            局部.批次 = 批次
            已初始化.put_nowait(threading.get_ident())

        def 读批次():
            同时工作.wait()
            return 局部.批次, threading.get_ident()

        参数 = ["六月"]
        with 创建线程池(2, 初始化函数=初始化, 初始化参数=参数) as 池:
            参数[0] = "七月"
            第一 = 池.submit(读批次)
            第二 = 池.submit(读批次)
            一, 二 = 第一.result(timeout=4), 第二.result(timeout=4)
            self.assertCountEqual([一[0], 二[0]], ["六月", "六月"])
            self.assertNotEqual(一[1], 二[1])
            self.assertEqual({已初始化.get_nowait(), 已初始化.get_nowait()}, {一[1], 二[1]})
            self.assertEqual(池.submit(lambda: 局部.批次).result(timeout=3), "六月")
            with self.assertRaises(queue.Empty):
                已初始化.get_nowait()

    def test_线程池无效参数(self):
        for 值 in (True, "2", 1.5):
            with self.subTest(值=值), self.assertRaises(TypeError):
                创建线程池(值)
        for 值 in (0, -1):
            with self.subTest(值=值), self.assertRaises(ValueError):
                创建线程池(值)
        with self.assertRaises(TypeError):
            创建线程池(2, 7)
        with self.assertRaises(TypeError):
            创建线程池(初始化函数="初始化")
        with self.assertRaises(TypeError):
            创建线程池(初始化函数=print, 初始化参数="x")
        with self.assertRaises(ValueError):
            创建线程池(初始化参数=("未使用",))

    def test_普通锁可重入锁并验证异常退出时释放(self):
        普通 = 创建线程锁()
        with 普通:
            self.assertFalse(普通.acquire(blocking=False))
            with 创建线程池(1) as 池:
                self.assertFalse(池.submit(普通.acquire, False).result(timeout=3))
        with self.assertRaises(RuntimeError):
            with 普通:
                raise RuntimeError("演示失败")
        self.assertTrue(普通.acquire(blocking=False))
        普通.release()

        可重入 = 创建线程锁(True)
        with 可重入:
            self.assertTrue(可重入.acquire(blocking=False))
            可重入.release()
        with self.assertRaises(TypeError):
            创建线程锁(1)

    def test_停止事件广播_清除不影响其他事件(self):
        停止 = 创建停止事件()
        self.assertFalse(停止.wait(0))
        self.assertTrue(创建停止事件(True).wait(0))
        准备 = threading.Barrier(3, timeout=3)

        def 等待():
            准备.wait()
            return 停止.wait(timeout=3)

        with 创建线程池(2) as 池:
            任务 = [池.submit(等待) for _ in range(2)]
            try:
                准备.wait()
            finally:
                停止.set()
            self.assertEqual([项.result(timeout=3) for 项 in 任务], [True, True])
        停止.clear()
        self.assertFalse(停止.is_set())
        with self.assertRaises(TypeError):
            创建停止事件("否")

    def test_队列先进先出_容量_任务确认(self):
        self.assertEqual(创建线程队列().maxsize, 0)
        队列 = 创建线程队列(2)
        for 值 in (None, "第二"):
            队列.put_nowait(值)
        with self.assertRaises(queue.Full):
            队列.put_nowait("第三")
        self.assertIsNone(队列.get_nowait())
        队列.task_done()
        self.assertEqual(队列.get_nowait(), "第二")
        队列.task_done()
        with self.assertRaises(ValueError):
            队列.task_done()
        with self.assertRaises(queue.Empty):
            队列.get_nowait()
        with self.assertRaises(ValueError):
            创建线程队列(-1)
        for 值 in (True, 1.1):
            with self.assertRaises(TypeError):
                创建线程队列(值)

    def test_信号量容量和归还限制(self):
        许可 = 创建信号量(2, 有界=True)
        with 许可, 许可:
            self.assertFalse(许可.acquire(blocking=False))
        with self.assertRaises(ValueError):
            许可.release()
        通知 = 创建信号量(0)
        self.assertFalse(通知.acquire(timeout=0))
        通知.release()
        self.assertTrue(通知.acquire(timeout=0))
        with self.assertRaises(ValueError):
            创建信号量(-1)
        with self.assertRaises(TypeError):
            创建信号量(True)
        with self.assertRaises(TypeError):
            创建信号量(1, 有界="是")

    def test_查询真实线程状态和名称(self):
        self.assertEqual(取当前线程名称(), threading.current_thread().name)
        self.assertFalse(线程是否运行(None))
        通知 = threading.Event()
        工作者 = threading.Thread(target=通知.wait, args=(3,), name="审核")
        self.assertFalse(线程是否运行(工作者))
        工作者.start()
        try:
            self.assertTrue(线程是否运行(工作者))
        finally:
            通知.set()
            工作者.join(timeout=3)
        self.assertFalse(线程是否运行(工作者))


class 定时器和线程本地测试(unittest.TestCase):
    def test_零秒仍异步执行且同名关键字会传递给回调(self):
        记录 = []
        调用线程 = threading.get_ident()

        def 回调(第一项, **参数):
            记录.append((threading.get_ident(), 第一项, 参数))

        定时器 = 延时执行(0, 回调, 5, 延时秒数="订单字段", 目标函数="标签", 守护线程="业务标记")
        try:
            self.assertIsInstance(定时器, threading.Timer)
            self.assertTrue(定时器.daemon)
            self.assertIsNone(定时器.join(timeout=3))
        finally:
            定时器.cancel()
            定时器.join(timeout=3)
        self.assertFalse(定时器.is_alive())
        self.assertEqual(len(记录), 1)
        线程号, 第一项, 参数 = 记录[0]
        self.assertNotEqual(线程号, 调用线程)
        self.assertEqual(第一项, 5)
        self.assertEqual(参数, {"延时秒数": "订单字段", "目标函数": "标签", "守护线程": "业务标记"})

    def test_在回调开始之前取消(self):
        已执行 = threading.Event()
        定时器 = 延时执行(3600, 已执行.set)
        try:
            定时器.cancel()
        finally:
            定时器.join(timeout=3)
        self.assertFalse(定时器.is_alive())
        self.assertFalse(已执行.is_set())

    def test_已开始的回调无法通过取消中断(self):
        开始 = threading.Event()
        允许结束 = threading.Event()
        已完成 = []

        def 回调():
            开始.set()
            已完成.append(允许结束.wait(timeout=3))

        定时器 = 延时执行(0.001, 回调)
        try:
            self.assertTrue(开始.wait(timeout=2))
            定时器.cancel()
            self.assertTrue(定时器.is_alive())
        finally:
            允许结束.set()
            定时器.join(timeout=3)
        self.assertEqual(已完成, [True])

    def test_无效延时在启动前即抛出异常(self):
        for 秒数 in (True, None, "1"):
            with self.subTest(秒数=秒数), self.assertRaises(TypeError):
                延时执行(秒数, str)
        for 秒数 in (-1, float("nan"), float("inf"), float("-inf"), threading.TIMEOUT_MAX + 1, 10 ** 500):
            with self.subTest(秒数=秒数), self.assertRaises(ValueError):
                延时执行(秒数, str)
        with self.assertRaises(TypeError):
            延时执行(0, None)
        with self.assertRaises(TypeError):
            延时执行(延时秒数=0, 目标函数=str)

    def test_同一线程本地对象在不同线程中相互隔离(self):
        本地 = 创建线程本地存储()
        self.assertIsInstance(本地, threading.local)
        本地.标记 = "主线程"
        会合 = threading.Barrier(2, timeout=3)

        def 登记(标记):
            初值 = getattr(本地, "标记", None)
            本地.标记 = 标记
            会合.wait()
            return 初值, 本地.标记

        with 创建线程池(2) as 池:
            早班 = 池.submit(登记, "早班")
            晚班 = 池.submit(登记, "晚班")
            self.assertEqual(早班.result(timeout=4), (None, "早班"))
            self.assertEqual(晚班.result(timeout=4), (None, "晚班"))
        self.assertEqual(本地.标记, "主线程")

    def test_池复用保留属性且允许显式清除(self):
        本地 = 创建线程本地存储()
        with 创建线程池(1) as 池:
            池.submit(setattr, 本地, "批次", "六月").result(timeout=3)
            self.assertEqual(池.submit(getattr, 本地, "批次").result(timeout=3), "六月")
            池.submit(delattr, 本地, "批次").result(timeout=3)
            self.assertFalse(池.submit(hasattr, 本地, "批次").result(timeout=3))
        with self.assertRaises(AttributeError):
            _ = 本地.批次


class 线程启动与等待测试(unittest.TestCase):
    def test_启动线程默认非守护且分别传递两类参数(self):
        放行 = threading.Event()
        记录 = []
        命名参数 = {"名称": "日报", "份数": 2}

        def 任务(编号, *, 名称, 份数):
            if 放行.wait(timeout=3):
                记录.append((编号, 名称, 份数, threading.current_thread().name))

        工作者 = 启动线程(任务, 12, 名称="导出器", 关键字参数=命名参数)
        try:
            命名参数["名称"] = "调用方更新"
            self.assertFalse(工作者.daemon)
            self.assertFalse(等待线程结束(工作者, 0))
        finally:
            放行.set()
            工作者.join(timeout=3)
        self.assertTrue(等待线程结束(工作者))
        self.assertEqual(记录, [(12, "日报", 2, "导出器")])
        独立 = 启动线程(str, 守护=True)
        self.assertTrue(独立.daemon)
        self.assertTrue(等待线程结束(独立, 3))

    def test_启动参数错误与线程启动异常立即抛出(self):
        for 参数 in ({"名称": 1}, {"守护": "否"}, {"关键字参数": []}, {"关键字参数": {1: "x"}}):
            with self.subTest(参数=参数), self.assertRaises(TypeError):
                启动线程(str, **参数)
        with self.assertRaises(TypeError):
            启动线程(42)
        with patch.object(threading.Thread, "start", side_effect=RuntimeError("线程资源不足")):
            with self.assertRaisesRegex(RuntimeError, "资源不足"):
                启动线程(str)

    def test_单线程与多个线程显式检查错误(self):
        已结束 = 启动线程(lambda: None)
        self.assertTrue(等待线程结束(已结束, 3))
        for 错误对象, 异常 in [(None, TypeError), (threading.current_thread(), RuntimeError),
                          (threading.Thread(), RuntimeError)]:
            with self.subTest(错误对象=错误对象), self.assertRaises(异常):
                等待线程结束(错误对象, 0)
            with self.assertRaises(异常):
                等待多个线程结束([已结束, 错误对象], 0)
        for 函数, 对象 in [(等待线程结束, 已结束), (等待多个线程结束, [])]:
            for 秒数, 异常 in [(True, TypeError), ("1", TypeError), (-1, ValueError),
                           (float("nan"), ValueError), (float("inf"), ValueError)]:
                with self.subTest(函数=函数.__name__, 秒数=秒数), self.assertRaises(异常):
                    函数(对象, 秒数)
        with self.assertRaises(TypeError):
            等待多个线程结束(None)

    def test_整组等待共用一个截止时刻(self):
        模块 = importlib.import_module("zfx.多线程.等待多个线程结束")
        线程组 = [Mock(spec=threading.Thread) for _ in range(3)]
        for 序号, 线程 in enumerate(线程组, 100):
            线程.ident = 序号
            线程.is_alive.return_value = False
        线程组[-1].is_alive.return_value = True
        with patch.object(模块, "monotonic", side_effect=[100, 101, 104, 111]):
            self.assertFalse(等待多个线程结束((线程 for 线程 in 线程组), 超时秒数=10))
        self.assertEqual([线程.join.call_args.kwargs["timeout"] for 线程 in 线程组], [9, 6, 0])

    def test_等待集合在超时后可以重试(self):
        放行 = threading.Event()
        已完 = 启动线程(str)
        后台 = 启动线程(放行.wait, 3)
        try:
            self.assertTrue(等待线程结束(已完, 2))
            self.assertTrue(等待多个线程结束([], 0))
            self.assertFalse(等待多个线程结束((已完, 后台), 0))
            self.assertTrue(线程是否运行(后台))
        finally:
            放行.set()
            后台.join(timeout=3)
        self.assertTrue(等待多个线程结束([已完, 后台, 后台]))

    def test_原有限并发入口的顺序与异常(self):
        self.assertEqual(限并发执行任务(pow, [(2, 3), (3, 2)], 2), [8, 9])
        with self.assertRaises(ValueError):
            限并发执行任务(int, ["无效"])
        with self.assertRaises(ValueError):
            限并发执行任务(str, [], 0)

    def test_安全打印保留标准输出参数与返回值(self):
        输出 = StringIO()
        self.assertIsNone(安全打印("日报", 12, sep="：", end="。", file=输出))
        self.assertEqual(输出.getvalue(), "日报：12。")


if __name__ == "__main__":
    unittest.main()
