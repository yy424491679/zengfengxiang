"""验证日志队列的集中写入、结束顺序和字段上下文。"""

import io
import logging
import multiprocessing
import unittest
from pathlib import Path
from queue import Full, Queue
from tempfile import TemporaryDirectory

from zfx.日志.创建队列记录器 import 创建队列记录器
from zfx.日志.启动日志监听 import 启动日志监听
from zfx.日志.绑定日志字段 import 绑定日志字段
from zfx.日志.临时日志级别 import 临时日志级别
from zfx.日志.记录耗时 import 记录耗时


def _子进程任务(信箱, 编号):
    日志 = 创建队列记录器(f"子进程{编号}", 信箱, 级别="调试")
    日志.debug("低优先级，不登记")
    for 序号 in range(5):
        日志.info("普通消息 %s-%s", 编号, 序号, extra={"批次": 编号})
    try:
        raise ValueError(f"测试异常{编号}")
    except ValueError:
        日志.exception("任务报错", extra={"批次": 编号})


class 队列与上下文测试(unittest.TestCase):
    def test_spawn进程集中写文件并排空异常堆栈(self):
        上下文 = multiprocessing.get_context("spawn")
        信箱 = 上下文.Queue(maxsize=1)
        进程组 = [上下文.Process(target=_子进程任务, args=(信箱, 编号)) for 编号 in (1, 2)]
        try:
            with TemporaryDirectory() as 目录:
                路径 = Path(目录, "队列.log")
                目标 = logging.Logger("服务", logging.INFO)
                with 路径.open("w", encoding="utf-8") as 文件:
                    输出 = logging.StreamHandler(文件)
                    输出.setFormatter(logging.Formatter("%(name)s %(批次)s %(message)s"))
                    目标.addHandler(输出)
                    with 启动日志监听(信箱, 目标):
                        for 进程 in 进程组:
                            进程.start()
                        for 进程 in 进程组:
                            进程.join(20)
                            self.assertEqual(进程.exitcode, 0)
                文本 = 路径.read_text(encoding="utf-8")
                self.assertEqual(文本.count("普通消息"), 10)
                self.assertEqual(文本.count("Traceback"), 2)
                self.assertNotIn("低优先级", 文本)
                for 编号 in (1, 2):
                    self.assertIn(f"子进程{编号} {编号} 普通消息 {编号}-4", 文本)
                    self.assertIn(f"ValueError: 测试异常{编号}", 文本)
        finally:
            for 进程 in 进程组:
                if 进程.is_alive():
                    进程.terminate()
                    进程.join()
            信箱.close()
            信箱.join_thread()

    def test_队列满报告且源记录器级别调整生效(self):
        信箱 = Queue(1)
        发送 = 创建队列记录器("重复名称", 信箱, 入队超时=0)
        self.assertIsNot(发送, 创建队列记录器("重复名称", 信箱))
        self.assertFalse(发送.isEnabledFor(logging.DEBUG))
        发送.setLevel(logging.DEBUG)
        发送.debug("第一条")
        with self.assertRaises(Full):
            发送.info("容量已满")
        self.assertEqual(信箱.get_nowait().msg, "第一条")

    def test_监听目标尊重各级过滤且可再次停止(self):
        信箱 = Queue()
        缓冲 = io.StringIO()
        目标 = logging.Logger("集中", logging.INFO)
        输出 = logging.StreamHandler(缓冲)
        输出.setLevel(logging.WARNING)
        目标.addHandler(输出)
        目标.addFilter(lambda 记录: 记录.name != "过滤")
        允许 = 创建队列记录器("允许", 信箱, 级别="调试")
        排除 = 创建队列记录器("过滤", 信箱)
        with 启动日志监听(信箱, 目标) as 监听:
            允许.debug("目标级别不足")
            允许.info("输出级别不足")
            排除.error("被过滤")
            允许.warning("保留")
        监听.stop()
        self.assertEqual(缓冲.getvalue(), "保留\n")
        self.assertEqual(信箱.unfinished_tasks, 0)
        with self.assertRaises(ValueError):
            启动日志监听(信箱, 排除)

    def test_监听输出异常可见且不阻止后续记录(self):
        信箱 = Queue()
        发送 = 创建队列记录器("来源", 信箱)
        缓冲 = io.StringIO()
        目标 = logging.Logger("目标")

        def 条件(记录):
            if 记录.msg == "异常":
                raise ValueError("过滤器错误")
            return True

        目标.addFilter(条件)
        目标.addHandler(logging.StreamHandler(缓冲))
        with self.assertRaises(RuntimeError) as 上下文:
            with 启动日志监听(信箱, 目标):
                发送.info("异常")
                发送.info("正常")
        self.assertIsInstance(上下文.exception.__cause__, ValueError)
        self.assertEqual(缓冲.getvalue(), "正常\n")

    def test_字段合并优先级及保留名(self):
        信箱 = Queue()
        原始 = 创建队列记录器("来源", 信箱)
        旧适配器 = logging.LoggerAdapter(原始, {"继承": 12, "来源": 1})
        字段 = {"来源": 2}
        新适配器 = 绑定日志字段(旧适配器, 字段, 来源=3)
        字段["来源"] = 99
        再绑定 = 绑定日志字段(新适配器, 任务=4)
        再绑定.info("测试", extra={"来源": 5})
        记录 = 信箱.get_nowait()
        self.assertEqual((记录.继承, 记录.来源, 记录.任务), (12, 5, 4))
        新适配器.info("原设置")
        self.assertEqual(信箱.get_nowait().来源, 3)
        with self.assertRaises(ValueError):
            绑定日志字段(原始, {"asctime": 23})

    def test_临时级别恢复继承并支持嵌套和异常(self):
        原始 = logging.Logger("直接实例", logging.WARNING)
        适配 = logging.LoggerAdapter(原始, {})
        self.assertFalse(原始.isEnabledFor(logging.DEBUG))
        with 临时日志级别(适配, "调试"):
            self.assertTrue(原始.isEnabledFor(logging.DEBUG))
            with self.assertRaises(ValueError):
                with 临时日志级别(适配, "ERROR"):
                    self.assertFalse(原始.isEnabledFor(logging.DEBUG))
                    raise ValueError("业务错误")
            self.assertTrue(原始.isEnabledFor(logging.DEBUG))
        self.assertFalse(原始.isEnabledFor(logging.DEBUG))
        子 = logging.getLogger("测试临时级别.子")
        with 临时日志级别(子, logging.INFO):
            self.assertEqual(子.level, logging.INFO)
        self.assertEqual(子.level, logging.NOTSET)

    def test_耗时成功失败并保留业务异常(self):
        信箱 = Queue(2)
        发送 = 创建队列记录器("计时", 信箱, 入队超时=0)
        with 记录耗时(发送, "解析", 级别="警告"):
            pass
        业务错误 = ValueError("空值")
        with self.assertRaises(ValueError) as 结果:
            with 记录耗时(发送, "导入"):
                raise 业务错误
        self.assertIs(结果.exception, 业务错误)
        # 此时队列已满，写日志失败也不能把原业务异常换成 queue.Full。
        with self.assertRaises(ValueError) as 结果:
            with 记录耗时(发送, "导入"):
                raise 业务错误
        self.assertIs(结果.exception, 业务错误)
        成功 = 信箱.get_nowait()
        失败 = 信箱.get_nowait()
        self.assertEqual((成功.操作名称, 成功.levelno), ("解析", logging.WARNING))
        self.assertGreaterEqual(成功.耗时秒, 0)
        self.assertIn("ValueError: 空值", 失败.exc_text)
        self.assertEqual(失败.levelno, logging.ERROR)


if __name__ == "__main__":
    unittest.main()
