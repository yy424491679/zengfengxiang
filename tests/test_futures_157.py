"""原生线程池、进程池及 Future 的中文接口回归。"""

import gc
from importlib import import_module
import inspect
import unittest
from concurrent.futures import (
    ALL_COMPLETED, FIRST_COMPLETED, FIRST_EXCEPTION, CancelledError,
    Future, ProcessPoolExecutor, ThreadPoolExecutor, TimeoutError,
)
from threading import Event
from unittest.mock import patch
from weakref import ref

from zfx.多线程.提交任务 import 提交任务
from zfx.多线程.取消任务 import 取消任务
from zfx.多线程.任务是否完成 import 任务是否完成
from zfx.多线程.取任务结果 import 取任务结果
from zfx.多线程.按完成顺序取任务 import 按完成顺序取任务
from zfx.多线程.等待一组任务 import 等待一组任务


class 任务接口测试(unittest.TestCase):
    def test_原生执行器与目标函数同名关键字(self):
        参数表 = list(inspect.signature(提交任务).parameters.values())
        self.assertTrue(all(参数.kind == 参数.POSITIONAL_ONLY for 参数 in 参数表[:2]))
        with ThreadPoolExecutor(max_workers=1) as 池:
            目标参数 = {"执行器": 1, "目标函数": 2, "参数": 3, "关键字参数": 4}
            任务 = 提交任务(池, dict, [("位置", 0)], **目标参数)
            self.assertIsInstance(任务, Future)
            self.assertEqual(取任务结果(任务, 2), {"位置": 0, **目标参数})
        with self.assertRaises(RuntimeError):
            提交任务(池, sum, [])
        self.assertTrue(任务是否完成(任务))
        self.assertFalse(取消任务(任务))

    def test_真实进程池(self):
        with ProcessPoolExecutor(max_workers=1) as 池:
            任务 = 提交任务(池, sorted, [3, 1, 4], reverse=True)
            self.assertEqual(取任务结果(任务, 20), [4, 3, 1])
            self.assertEqual(list(按完成顺序取任务([任务], 0)), [任务])

    def test_结果保留原异常与空值(self):
        待处理 = Future()
        with self.assertRaises(TimeoutError):
            取任务结果(待处理, 0)
        self.assertFalse(任务是否完成(待处理))
        待处理.set_result(None)
        self.assertIsNone(取任务结果(待处理))
        for 原异常 in (ValueError("输入不合法"), TimeoutError("任务自身超时"),
                    CancelledError("目标主动抛错")):
            with self.subTest(异常=type(原异常)):
                失败项 = Future()
                失败项.set_exception(原异常)
                self.assertTrue(任务是否完成(失败项))
                with self.assertRaises(type(原异常)) as 捕获:
                    取任务结果(失败项)
                self.assertIs(捕获.exception, 原异常)
                其他 = Future()
                self.assertEqual(等待一组任务([失败项, 其他], 1, "首次异常"), ({失败项}, {其他}))

    def test_线程池排队取消和运行中任务(self):
        已启动, 放行 = Event(), Event()

        def 占用线程():
            已启动.set()
            放行.wait()
            return 7

        with ThreadPoolExecutor(max_workers=1) as 池:
            首项 = 提交任务(池, 占用线程)
            try:
                self.assertTrue(已启动.wait(3))
                self.assertFalse(任务是否完成(首项))
                self.assertFalse(取消任务(首项))
                排队项 = 提交任务(池, int, "12")
                通知 = 按完成顺序取任务([首项, 排队项], 2)
                self.assertTrue(取消任务(排队项))
                self.assertTrue(取消任务(排队项))
                self.assertTrue(任务是否完成(排队项))
                self.assertIs(next(通知), 排队项)
                with self.assertRaises(CancelledError):
                    取任务结果(排队项)
                self.assertEqual(等待一组任务([首项, 排队项], 0), ({排队项}, {首项}))
            finally:
                放行.set()
            self.assertEqual(list(通知), [首项])
            self.assertEqual(取任务结果(首项), 7)

    def test_完成顺序与重复任务(self):
        甲, 乙, 丙 = Future(), Future(), Future()
        顺序 = 按完成顺序取任务(项 for 项 in [甲, 乙, 丙, 甲, 乙])
        for 项 in (丙, 甲, 乙):
            项.set_result(1)
        self.assertEqual(list(顺序), [丙, 甲, 乙])
        self.assertEqual(list(按完成顺序取任务([])), [])
        self.assertEqual(等待一组任务([]), (set(), set()))

    def test_整组等待共用总预算(self):
        # 控制单调时钟，避免短促休眠造成间歇性失败。
        快, 慢 = Future(), Future()
        排序模块 = import_module("zfx.多线程.按完成顺序取任务")
        with patch.object(排序模块, "monotonic", side_effect=[10, 10.5, 12]):
            通知 = 按完成顺序取任务([快, 慢], 1)
            快.set_result("已完成")
            self.assertIs(next(通知), 快)
            with self.assertRaises(TimeoutError):
                next(通知)
        self.assertFalse(慢.done())

    def test_等待集合不重叠且不丢任务(self):
        正常, 待定 = Future(), Future()
        正常.set_result(None)
        for 条件 in ("全部完成", "任一完成", "首次异常", ALL_COMPLETED,
                   FIRST_COMPLETED, FIRST_EXCEPTION):
            with self.subTest(条件=条件):
                已完成, 未完成 = 等待一组任务([正常, 待定, 正常], 0, 条件)
                self.assertEqual(已完成, {正常})
                self.assertEqual(未完成, {待定})
        with self.assertRaises(ValueError):
            等待一组任务([], 等待条件="未知条件")

    def test_已取消且永不被执行器领取的任务(self):
        原生任务 = Future()
        原生任务.cancel()
        self.assertEqual(list(按完成顺序取任务([原生任务], 0)), [原生任务])
        self.assertEqual(等待一组任务([原生任务], 0), ({原生任务}, set()))

        放行 = Event()
        with ThreadPoolExecutor(max_workers=1) as 池:
            首项 = 池.submit(放行.wait)
            排队项 = 池.submit(int, "3")
            try:
                池.shutdown(wait=False, cancel_futures=True)
                self.assertTrue(排队项.cancelled())
                self.assertEqual(等待一组任务([首项, 排队项], 0), ({排队项}, {首项}))
                self.assertEqual(list(按完成顺序取任务([排队项], 0)), [排队项])
            finally:
                放行.set()

    def test_等待期间取消会立即唤醒(self):
        已订阅 = Event()

        class 可观察任务(Future):
            def add_done_callback(self, fn):
                super().add_done_callback(fn)
                已订阅.set()

        任务 = 可观察任务()
        with ThreadPoolExecutor(max_workers=1) as 池:
            等待者 = 池.submit(等待一组任务, [任务], 4)
            self.assertTrue(已订阅.wait(2))
            任务.cancel()
            self.assertEqual(等待者.result(timeout=1), ({任务}, set()))

    def test_取消不会触发首次异常(self):
        已订阅 = Event()

        class 可观察任务(Future):
            def add_done_callback(self, fn):
                super().add_done_callback(fn)
                已订阅.set()

        已取消, 故障项 = Future(), 可观察任务()
        已取消.cancel()
        with ThreadPoolExecutor(max_workers=1) as 池:
            等待者 = 池.submit(等待一组任务, [已取消, 故障项], 4, "首次异常")
            self.assertTrue(已订阅.wait(2))
            self.assertFalse(等待者.done())
            故障项.set_exception(RuntimeError("故障"))
            self.assertEqual(等待者.result(1), ({已取消, 故障项}, set()))

    def test_重复等待及时释放监听者(self):
        长任务 = Future()
        with patch.object(长任务, "add_done_callback", wraps=长任务.add_done_callback) as 注册:
            for _ in range(15):
                self.assertEqual(等待一组任务([长任务], 0), (set(), {长任务}))
            self.assertEqual(注册.call_count, 1)

            短任务 = Future()
            引用 = ref(短任务)
            提前关闭 = 按完成顺序取任务([短任务, 长任务])
            短任务.set_result("可释放")
            提前关闭.close()
            del 提前关闭, 短任务
            gc.collect()
            self.assertIsNone(引用())
            self.assertEqual(注册.call_count, 1)
        self.assertTrue(长任务.cancel())

    def test_多个等待者可以收到同一个任务(self):
        甲, 乙 = Future(), Future()
        第一组 = 按完成顺序取任务([甲, 乙], 1)
        第二组 = 按完成顺序取任务([乙], 1)
        乙.cancel()
        甲.set_result(2)
        self.assertEqual(list(第一组), [乙, 甲])
        self.assertEqual(list(第二组), [乙])
