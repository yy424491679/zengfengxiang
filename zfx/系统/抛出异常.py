
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.系统"

# 保留旧版脚本可以从本模块导入的辅助名称。
import signal
import time
from threading import Event
from typing import NoReturn
from ._屏蔽中断信号 import _屏蔽中断信号
from ._永久休眠 import _永久休眠


def 抛出异常(提示内容: str) -> NoReturn:
    """打印异常说明并让程序进入永久等待状态。

    功能说明:
        - 这个函数用于在出现严重错误时，打印一段异常说明，然后让程序停在原地不再继续往下执行。
        - 它不是 Python 常见的 ``raise`` 写法，而是用“提示 + 长时间挂起”的方式阻止程序继续运行。
        - 这个函数一旦真正执行，就不会自动返回，所以更适合你明确想让程序彻底停住的场景。

    Args:
        提示内容 (str): 要显示给用户的异常说明文字。

    Returns:
        NoReturn: 进入永久等待，正常情况下不会返回。
    """
    系统时间 = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"程序异常：{提示内容}\n程序已进入安全保护状态 | {系统时间}。")
    _屏蔽中断信号()
    _永久休眠()


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 将实际的信号设置和永久等待替换为记录器，示例会立即返回。
    with patch("__main__._屏蔽中断信号"), patch("__main__._永久休眠") as 等待:
        print("示例1：文字提示")
        抛出异常("测试配置为空")

        print("示例2：中文和编号")
        抛出异常("订单 12：缺少金额")

        print("示例3：空提示")
        抛出异常("")

        print("示例4：多行提示")
        抛出异常("配置有误\n请检查目录")

        print("示例5：保留异常原因")
        try:
            int("无效数量")
        except ValueError as 错误:
            抛出异常(str(错误))

        print("示例6：应用场景：给缺少必要字段的任务登记错误")
        任务 = {"名称": "月报"}
        if "目录" not in 任务:
            抛出异常(f"{任务['名称']}缺少输出目录")
        print("模拟等待调用次数", 等待.call_count)
