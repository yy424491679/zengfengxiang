# 安全打印.py
import threading
from typing import Any

_打印锁 = threading.Lock()


def 安全打印(*args: Any, **kwargs: Any) -> None:
    """
    在线程环境中安全打印，避免多线程输出交叉。

    功能说明:
        使用全局锁包裹 print，确保同一时刻只有一个线程在输出。
        适合调试、进度日志等需要可读性的场景。

    参数：
        *args: 传递给内置 print 的位置参数。
        **kwargs: 传递给内置 print 的关键字参数（如 end、sep、flush）。

    返回值：
        None
    """
    with _打印锁:
        print(*args, **kwargs)


if __name__ == "__main__":
    from io import StringIO
    from threading import Thread
    print("示例1：输出一行文字")
    安全打印("任务开始")

    print("示例2：输出多个值")
    安全打印("订单", 12)

    print("示例3：自定义分隔符")
    安全打印("日报", "完成", sep="：")

    print("示例4：输出空行")
    安全打印()

    print("示例5：写入内存文本")
    记录 = StringIO()
    安全打印("已保存", file=记录)
    print(记录.getvalue().strip())

    print("示例6：应用场景：多线程汇总进度")
    线程们 = [Thread(target=安全打印, args=("完成", 编号)) for 编号 in (1, 2)]
    for 线程 in 线程们:
        线程.start()
    for 线程 in 线程们:
        线程.join()
    安全打印("全部完成")
