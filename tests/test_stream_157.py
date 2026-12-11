"""验证两个分类共用的流式调度：读入上限、失败记录和退出清理。"""

import gc
import unittest
from concurrent.futures import CancelledError, Future, ThreadPoolExecutor
from contextlib import closing
from threading import Event
from weakref import ref

from zfx import 多线程, 多进程


class 逐项获取执行结果测试(unittest.TestCase):
    def test_成功失败和正常空值(self):
        def 转换(值):
            return None if 值 == "" else int(值)

        with ThreadPoolExecutor(max_workers=2) as 池:
            记录 = sorted(多线程.逐项获取执行结果(池, 转换, ["7", "坏值", ""]),
                        key=lambda 行: 行["序号"])
        self.assertEqual([行["成功"] for 行 in 记录], [True, False, True])
        self.assertEqual([行["结果"] for 行 in 记录], [7, None, None])
        self.assertIsInstance(记录[1]["异常"], ValueError)
        self.assertIsNone(记录[2]["异常"])
        self.assertIs(多线程.逐项获取执行结果, 多进程.逐项获取执行结果)

    def test_不会提前读完整个输入(self):
        已读取 = []

        def 输入():
            for i in range(30):
                已读取.append(i)
                yield (i, 2)

        with ThreadPoolExecutor(max_workers=2) as 池:
            with closing(多线程.逐项获取执行结果(池, pow, 输入(), 最大在途数=3)) as 流:
                self.assertEqual(已读取, [])
                一条 = next(流)
                self.assertEqual(一条["结果"], 一条["序号"] ** 2)
                self.assertEqual(已读取, [0, 1, 2])
                next(流)
                self.assertEqual(已读取, [0, 1, 2, 3])
        self.assertEqual(len(已读取), 4)

    def test_已取消任务及时返回并能关闭待处理任务(self):
        class 可控池:
            def __init__(self):
                self.任务 = []

            def submit(self, *_):
                f = Future()
                self.任务.append(f)
                if len(self.任务) == 2:
                    f.cancel()
                return f

        池 = 可控池()
        with closing(多线程.逐项获取执行结果(池, str, [1, 2], 最大在途数=2)) as 流:
            一条 = next(流)
            self.assertEqual(一条["序号"], 1)
            self.assertIsInstance(一条["异常"], CancelledError)
        self.assertTrue(池.任务[0].cancelled())

    def test_输入或提交失败时清理已领取的任务(self):
        class 拒绝后续任务的池:
            def __init__(self):
                self.第一个 = Future()

            def submit(self, 函数, 参数):
                if 参数 == 2:
                    raise RuntimeError("池已关闭")
                return self.第一个

        def 中断的输入():
            yield 1
            raise OSError("输入已断开")

        for 输入, 错误 in [([1, 2], RuntimeError), (中断的输入(), OSError)]:
            池 = 拒绝后续任务的池()
            with self.assertRaises(错误):
                list(多线程.逐项获取执行结果(池, str, 输入))
            self.assertTrue(池.第一个.cancelled())

    def test_参数边界及独立所有权(self):
        with ThreadPoolExecutor(max_workers=1) as 池:
            self.assertEqual(list(多线程.逐项获取执行结果(池, pow, [])), [])
            for 值, 异常 in [(0, ValueError), (-1, ValueError), (True, TypeError)]:
                with self.assertRaises(异常):
                    list(多线程.逐项获取执行结果(池, pow, [], 最大在途数=值))
            self.assertEqual(池.submit(pow, 2, 4).result(timeout=2), 16)

    def test_保留失败记录不持有其他成功任务的输入(self):
        class 输入对象:
            pass

        原错误 = ValueError("任务数据错误")

        def 处理(输入):
            if 输入 is None:
                raise 原错误
            return 1

        其他输入 = 输入对象()
        输入引用 = ref(其他输入)
        with ThreadPoolExecutor(max_workers=1) as 池:
            失败记录 = [行 for 行 in 多线程.逐项获取执行结果(
                池, 处理, [None, 其他输入], 最大在途数=1
            ) if not 行["成功"]]
        del 其他输入
        gc.collect()
        self.assertIs(失败记录[0]["异常"], 原错误)
        self.assertIsNone(输入引用(), "已耗尽的流仍被业务异常占用")

    def test_关闭结果流后长任务不延长其他结果的寿命(self):
        长任务已启动, 长任务放行 = Event(), Event()
        结果任务已启动, 结果任务放行, 结果已投递 = Event(), Event(), Event()
        结果引用, 任务引用 = [], []

        class 报表:
            pass

        class 可观察线程池(ThreadPoolExecutor):
            def submit(self, *args, **kwargs):
                任务 = super().submit(*args, **kwargs)
                任务引用.append(ref(任务))
                return 任务

        def 生成报表(编号):
            if 编号 == 0:
                return "首项"
            if 编号 == 1:
                长任务已启动.set()
                长任务放行.wait()
                return None
            结果任务已启动.set()
            结果任务放行.wait()
            内容 = 报表()
            结果引用.append(ref(内容))
            return 内容

        with 可观察线程池(max_workers=3) as 池:
            try:
                with closing(多线程.逐项获取执行结果(
                    池, 生成报表, [0, 1, 2], 最大在途数=3
                )) as 结果流:
                    self.assertEqual(next(结果流)["结果"], "首项")
                    self.assertTrue(长任务已启动.wait(3))
                    self.assertTrue(结果任务已启动.wait(3))
                    # 此回调排在结果流自己的完成通知之后。
                    任务引用[2]().add_done_callback(lambda _: 结果已投递.set())
                    结果任务放行.set()
                    self.assertTrue(结果已投递.wait(3))
                gc.collect()
                self.assertIsNone(结果引用[0](), "流已关闭，未领取的报表仍被长任务占用")
            finally:
                结果任务放行.set()
                长任务放行.set()
