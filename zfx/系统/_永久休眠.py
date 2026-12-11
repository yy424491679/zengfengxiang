from itertools import repeat
import time
from threading import Event
from typing import NoReturn


def _永久休眠() -> NoReturn:
    """让当前执行线程停留在持续等待状态。

    功能说明:
        让当前执行流程持续等待；演示只模拟有限的等待轮次。

    Returns:
        NoReturn: 持续等待，不会正常返回。
    """
    for _ in repeat(None):
        try:
            Event().wait(3600)
        except BaseException:
            try:
                time.sleep(3600)
            except BaseException:
                continue


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 演示中限制轮次并替换计时器，因此脚本会立即结束。
    with patch("__main__.repeat") as 轮次, patch("__main__.Event") as 事件, patch.object(time, "sleep") as 后备:
        print("示例1：等待一次")
        轮次.return_value = range(1)
        _永久休眠()
        print(事件.return_value.wait.call_count)

        print("示例2：不开始等待")
        轮次.return_value = range(0)
        _永久休眠()
        print("已跳过")

        print("示例3：连续两次等待")
        轮次.return_value = range(2)
        _永久休眠()
        print(事件.return_value.wait.call_count)

        print("示例4：主等待器出错")
        事件.return_value.wait.side_effect = OSError()
        _永久休眠()
        print(后备.called)

        print("示例5：后备计时器也不可用")
        后备.side_effect = OSError()
        _永久休眠()
        print("模拟轮次已结束")

        print("示例6：应用场景：核对模拟等待记录")
        事件.return_value.wait.side_effect = None
        事件.return_value.wait.reset_mock()
        轮次.return_value = range(3)
        _永久休眠()
        print({"登记的等待轮次": 事件.return_value.wait.call_count})
