"""使用真实 spawn 子进程验证进程池、同步对象和队列的生命周期。"""

import importlib
import multiprocessing
import os
import sys
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from queue import Full
from unittest.mock import Mock, patch

from zfx.多进程.共享值_累加 import 共享值_累加
from zfx.多进程.创建停止事件 import 创建停止事件
from zfx.多进程.创建共享值 import 创建共享值
from zfx.多进程.创建有界信号量 import 创建有界信号量
from zfx.多进程.创建管理器 import 创建管理器
from zfx.多进程.创建进程池 import 创建进程池
from zfx.多进程.创建进程队列 import 创建进程队列
from zfx.多进程.取可用CPU数 import 取可用CPU数
from zfx.多进程.取当前进程信息 import 取当前进程信息
from zfx.多进程.启动进程 import 启动进程
from zfx.多进程 import (
    创建进程锁, 查询进程状态, 等待多个进程结束, 等待进程结束, 终止进程, 进程是否运行,
    队列_尝试取出, 队列_尝试放入,
)
from zfx.多进程.限并发执行任务 import 限并发执行任务


def _绑定计数器(计数器):
    global _工作计数
    _工作计数 = 计数器


def _批量登记(次数):
    for _ in range(次数):
        共享值_累加(_工作计数)
    return 次数


def _等待释放(编号, 信号):
    if not 信号.wait(12):
        raise TimeoutError("主进程未发出释放信号")
    return 编号


def _等待或放行(编号, 通知):
    if 编号 == 1:
        通知.set()
        return "第二项"
    if not 通知.wait(12):
        raise TimeoutError("第二项没有完成通知")
    return None


def _占用通道(名额, 停止, 就绪, 输出, *, 标签):
    with 名额:
        就绪.set()
        已收到 = 停止.wait(12)
        输出.put((标签, 已收到, 取当前进程信息()))


def _登记两列(锁, 计数, 次数):
    for _ in range(次数):
        with 锁:
            计数[0] += 1
            计数[1] += 2


class 进程池测试(unittest.TestCase):
    def test_spawn_进程身份与多次复用(self):
        当前 = 取当前进程信息()
        with 创建进程池(1, 启动方式="spawn") as 池:
            第一份 = 池.submit(取当前进程信息).result(timeout=15)
            第二份 = 池.submit(取当前进程信息).result(timeout=15)
        self.assertEqual(当前["PID"], os.getpid())
        self.assertEqual(第一份["父PID"], 当前["PID"])
        self.assertNotEqual(第一份["PID"], 当前["PID"])
        self.assertEqual(第一份["PID"], 第二份["PID"])
        self.assertIsInstance(第一份["守护进程"], bool)
        with self.assertRaises(RuntimeError):
            池.submit(int)

    def test_初始化函数跨进程累计共享值(self):
        计数 = 创建共享值("q", 3, 启动方式="spawn")
        with 创建进程池(3, 启动方式="spawn", 初始化函数=_绑定计数器, 初始化参数=(计数,)) as 池:
            self.assertEqual(list(池.map(_批量登记, [150] * 8)), [150] * 8)
        self.assertEqual(计数.value, 1203)

    def test_有序返回_真实空值与元组展开(self):
        with 创建管理器(启动方式="spawn") as 管理器:
            通知 = 管理器.Event()
            self.assertEqual(限并发执行任务(
                _等待或放行, [(0, 通知), (1, 通知)], 2, 启动方式="spawn"
            ), [None, "第二项"])
        self.assertEqual(限并发执行任务(sum, [[3, 7], [2]], 1, 启动方式="spawn"), [10, 2])
        self.assertEqual(限并发执行任务(pow, [], 1, 启动方式="spawn"), [])

    def test_输入只消耗到在途上限(self):
        with 创建管理器(启动方式="spawn") as 管理器:
            放行 = 管理器.Event()
            在途已满 = threading.Event()
            读取第四条 = threading.Event()

            def 参数来源():
                for 位置 in range(6):
                    if 位置 == 2:
                        在途已满.set()
                    if 位置 == 3:
                        读取第四条.set()
                    yield 位置, 放行

            with ThreadPoolExecutor(max_workers=1) as 控制线程:
                任务 = 控制线程.submit(
                    限并发执行任务, _等待释放, 参数来源(), 3, 启动方式="spawn"
                )
                try:
                    self.assertTrue(在途已满.wait(10))
                    self.assertFalse(读取第四条.wait(0.25))
                finally:
                    放行.set()
                self.assertEqual(任务.result(timeout=20), list(range(6)))

    def test_任务失败时停止读取并释放工作进程(self):
        已取 = []

        def 参数来源():
            for 项 in ["无法转整数", "2", "3"]:
                已取.append(项)
                yield 项

        之前 = {p.pid for p in multiprocessing.active_children()}
        with self.assertRaises(ValueError):
            限并发执行任务(int, 参数来源(), 1, 启动方式="spawn")
        self.assertEqual(已取, ["无法转整数"])
        self.assertFalse({p.pid for p in multiprocessing.active_children()} - 之前)

    def test_输入迭代失败也能回收进程池(self):
        def 损坏的来源():
            yield 1
            raise RuntimeError("输入中断")

        之前 = {p.pid for p in multiprocessing.active_children()}
        with self.assertRaisesRegex(RuntimeError, "输入中断"):
            限并发执行任务(abs, 损坏的来源(), 2, 启动方式="spawn")
        self.assertFalse({p.pid for p in multiprocessing.active_children()} - 之前)

    def test_无效参数在主进程报告(self):
        for 值 in (True, 0, -1, 1.5):
            with self.subTest(值=值), self.assertRaises(ValueError):
                创建进程池(值)
            with self.subTest(值=值), self.assertRaises(ValueError):
                限并发执行任务(abs, [], 值)
        with self.assertRaises(TypeError):
            限并发执行任务(None, [], 1)
        with self.assertRaises(TypeError):
            创建进程池(1, 初始化参数="123")


class 进程通信测试(unittest.TestCase):
    def test_直接启动名称关键字_信号量_协作停止(self):
        名额 = 创建有界信号量(1, 启动方式="spawn")
        就绪 = 创建停止事件(启动方式="spawn")
        停止 = 创建停止事件(启动方式="spawn")
        输出 = 创建进程队列(1, 启动方式="spawn")
        try:
            工作 = 启动进程(
                _占用通道, 名额, 停止, 就绪, 输出, 名称="报表作业", 守护=False,
                启动方式="spawn", 关键字参数={"标签": "早班"},
            )
            try:
                self.assertTrue(就绪.wait(10))
                self.assertFalse(名额.acquire(block=False))
                停止.set()
                取到, 记录 = 队列_尝试取出(输出, 超时秒数=10)
                self.assertTrue(取到)
                标签, 已收到, 信息 = 记录
                self.assertEqual((标签, 已收到), ("早班", True))
                self.assertEqual((信息["名称"], 信息["父PID"]), ("报表作业", os.getpid()))
                self.assertIs(信息["守护进程"], False)
            finally:
                停止.set()
                工作.join(12)
                if 工作.is_alive():
                    工作.terminate()
                    工作.join(5)
            self.assertEqual(工作.exitcode, 0)
            self.assertTrue(名额.acquire(block=False))
            名额.release()
        finally:
            输出.close()
            输出.join_thread()

    def test_队列容量_真实_None_超时与关闭(self):
        输出 = 创建进程队列(1, 启动方式="spawn")
        try:
            self.assertEqual(队列_尝试取出(输出), (False, None))
            self.assertTrue(队列_尝试放入(输出, None, 超时秒数=1))
            with self.assertRaises(Full):
                输出.put_nowait(1)
            self.assertEqual(队列_尝试取出(输出, 3), (True, None))
            self.assertEqual(队列_尝试取出(输出, 0.01), (False, None))
            输出.put("记录")
            self.assertEqual(队列_尝试取出(输出, None), (True, "记录"))
            for 时间 in (-1, float("nan"), float("inf")):
                with self.assertRaises(ValueError):
                    队列_尝试取出(输出, 时间)
        finally:
            输出.close()
            输出.join_thread()
        with self.assertRaises((OSError, ValueError)):
            队列_尝试取出(输出)

    def test_共用非递归锁也能安全累加(self):
        上下文 = multiprocessing.get_context("spawn")
        计数 = 上下文.Value("q", 7, lock=上下文.Lock())
        作业 = 启动进程(共享值_累加, 计数, -2, 启动方式="spawn")
        try:
            作业.join(10)
            self.assertFalse(作业.is_alive(), "更新共享值时发生了重复加锁")
            self.assertEqual((作业.exitcode, 计数.value), (0, 5))
        finally:
            if 作业.is_alive():
                作业.terminate()
                作业.join(5)

    def test_管理器退出后保留普通快照(self):
        with 创建管理器(启动方式="spawn") as 管理器:
            记录 = 管理器.dict()
            子进程 = 启动进程(记录.update, {"新闻": 3}, 启动方式="spawn")
            子进程.join(10)
            self.assertEqual(子进程.exitcode, 0)
            快照 = dict(记录)
        self.assertEqual(快照, {"新闻": 3})

    def test_无效通信参数(self):
        for 创建 in (创建进程队列, 创建有界信号量):
            for 数量 in (True, -1, 1.5):
                with self.assertRaises(ValueError):
                    创建(数量)
        with self.assertRaises(ValueError):
            创建有界信号量(0)
        with self.assertRaises(TypeError):
            启动进程(None)
        with self.assertRaises(TypeError):
            启动进程(print, 关键字参数=[1])
        with self.assertRaises(ValueError):
            创建停止事件(启动方式="未知")

    def test_可用CPU数及降级路径(self):
        self.assertGreaterEqual(取可用CPU数(), 1)
        with patch.object(os, "process_cpu_count", return_value=3, create=True):
            self.assertEqual(取可用CPU数(), 3)
        with patch.object(os, "process_cpu_count", return_value=None, create=True), \
             patch.object(os, "sched_getaffinity", return_value={2, 4}, create=True):
            self.assertEqual(取可用CPU数(), 2)
        with patch.object(os, "process_cpu_count", side_effect=OSError(), create=True), \
             patch.object(os, "sched_getaffinity", side_effect=OSError(), create=True), \
             patch.object(os, "name", "posix"), patch.object(os, "cpu_count", return_value=None):
            self.assertEqual(取可用CPU数(), 1)


class 进程生命周期测试(unittest.TestCase):
    def test_运行中的状态_超时_协作结束(self):
        许可 = 创建停止事件(启动方式="spawn")
        工作 = 启动进程(许可.wait, 15, 名称="等待许可", 启动方式="spawn")
        try:
            self.assertTrue(进程是否运行(工作))
            self.assertEqual(查询进程状态(工作), {
                "名称": "等待许可", "PID": 工作.pid, "是否运行": True,
                "退出代码": None, "守护进程": False,
            })
            self.assertFalse(等待进程结束(工作, 超时秒数=0))
            self.assertFalse(等待多个进程结束([工作], 超时秒数=0.02))
        finally:
            许可.set()
            工作.join(10)
            if 工作.is_alive():
                工作.terminate()
                工作.join(5)
        self.assertTrue(等待进程结束(工作, 0))
        self.assertFalse(进程是否运行(工作))
        self.assertEqual(查询进程状态(工作)["退出代码"], 0)
        工作.close()
        with self.assertRaises(ValueError):
            查询进程状态(工作)

    def test_整个批次共享单调时钟预算(self):
        等待模块 = importlib.import_module("zfx.多进程.等待多个进程结束")
        时钟 = [100.0]
        收到 = []
        def 模拟工作(耗时, 退出代码):
            def 模拟等待(秒数):
                收到.append(秒数)
                时钟[0] += 耗时
            return Mock(exitcode=退出代码, join=Mock(side_effect=模拟等待))
        批次 = [模拟工作(4, 0), 模拟工作(3, 1), 模拟工作(3, None)]
        with patch.object(等待模块, "time") as 计时:
            计时.monotonic.side_effect = lambda: 时钟[0]
            self.assertFalse(等待多个进程结束(iter(批次), 超时秒数=10))
        self.assertEqual(收到, [10, 6, 3])
        self.assertTrue(等待多个进程结束([], 超时秒数=0))
        for 值, 异常 in [(True, TypeError), ("1", TypeError), (-1, ValueError), (float("nan"), ValueError)]:
            with self.subTest(值=值), self.assertRaises(异常):
                等待多个进程结束([], 值)

    def test_进程锁在两个实际子进程中保护同一对数值(self):
        上下文 = multiprocessing.get_context("spawn")
        计数 = 上下文.Array("q", [0, 0], lock=False)
        锁 = 创建进程锁(启动方式="spawn")
        with 锁:
            self.assertFalse(锁.acquire(False))
        递归锁 = 创建进程锁(可重入=True, 启动方式="spawn")
        with 递归锁:
            self.assertTrue(递归锁.acquire(False))
            递归锁.release()
        进程组 = [启动进程(_登记两列, 锁, 计数, 500, 启动方式="spawn") for _ in range(2)]
        try:
            self.assertTrue(等待多个进程结束(进程组, 12))
            self.assertEqual([工作.exitcode for 工作 in 进程组], [0, 0])
            self.assertEqual(list(计数), [1000, 2000])
        finally:
            for 工作 in 进程组:
                if 工作.is_alive():
                    工作.terminate()
                工作.join(5)

    def test_强制终止只处理正在运行的子进程(self):
        工作 = 启动进程(time.sleep, 15, 名称="超时测试", 守护=True, 启动方式="spawn")
        try:
            self.assertIs(查询进程状态(工作)["守护进程"], True)
            for 超时 in [-1, float("inf")]:
                with self.assertRaises(ValueError):
                    终止进程(工作, 超时)
            self.assertTrue(进程是否运行(工作))
            self.assertTrue(终止进程(工作, 超时秒数=8))
            self.assertFalse(进程是否运行(工作))
            self.assertNotEqual(工作.exitcode, 0)
        finally:
            if 工作.is_alive():
                工作.terminate()
            工作.join(5)
        已结束 = 启动进程(sys.exit, 7, 启动方式="spawn")
        self.assertTrue(等待进程结束(已结束, 10))
        with patch.object(已结束, "terminate", side_effect=AssertionError("已自然退出")):
            self.assertTrue(终止进程(已结束, 0))
        self.assertEqual(已结束.exitcode, 7)

    def test_未启动_本进程_不正确的终止对象(self):
        未启动 = multiprocessing.get_context("spawn").Process()
        self.assertFalse(进程是否运行(未启动))
        状态 = 查询进程状态(未启动)
        self.assertIsNone(状态["PID"])
        self.assertIsNone(状态["退出代码"])
        with self.assertRaisesRegex(ValueError, "子进程尚未启动"):
            等待进程结束(未启动, 0)
        with self.assertRaisesRegex(ValueError, "子进程尚未启动"):
            等待多个进程结束([未启动], 0)
        for 对象 in [未启动, multiprocessing.current_process()]:
            with self.assertRaises(ValueError):
                终止进程(对象)
        with self.assertRaises(TypeError):
            终止进程("进程1")


if __name__ == "__main__":
    multiprocessing.freeze_support()
    unittest.main()
