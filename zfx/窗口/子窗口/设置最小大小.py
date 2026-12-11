from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int], int]


def 设置最小大小(子窗口对象: Any, 大小: 窗口大小类型, 高度: Optional[int] = None) -> bool:
    """
    功能说明:
        设置子窗口允许缩小到的最小宽度和最小高度，防止窗口被拖得太小。

    参数:
        子窗口对象:
            由 子窗口.创建() 创建出来的子窗口对象。
        大小:
            最小大小，可以写成 "300x200"、(300, 200)，也兼容旧写法中的宽度。
        高度:
            兼容旧写法，和宽度分开传入时使用，例如 设置最小大小(窗口, 300, 200)。

    返回:
        设置成功返回 True，失败返回 False。
    """
    try:
        解析结果 = _解析窗口大小(大小, 高度)
        if 解析结果 is None:
            return False
        宽度, 高度值 = 解析结果
        子窗口对象.minsize(宽度, 高度值)
        return True
    except Exception:
        return False


def _解析窗口大小(大小: 窗口大小类型, 高度: Optional[int] = None) -> Optional[Tuple[int, int]]:
    try:
        if 高度 is not None:
            宽度值 = int(大小)
            高度值 = int(高度)
        elif isinstance(大小, str):
            标准大小 = 大小.lower().replace(" ", "")
            if "x" not in 标准大小:
                return None
            宽度文本, 高度文本 = 标准大小.split("x", 1)
            宽度值 = int(宽度文本)
            高度值 = int(高度文本)
        elif isinstance(大小, Sequence) and len(大小) == 2:
            宽度值 = int(大小[0])
            高度值 = int(大小[1])
        else:
            return None

        if 宽度值 <= 0 or 高度值 <= 0:
            return None
        return 宽度值, 高度值
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块

    # ===== 示例1：设置最小大小 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最小大小(窗口, 300, 200))
    父窗口.destroy()

    # ===== 示例2：字符串数字也可以设置 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最小大小(窗口, "320", "220"))
    父窗口.destroy()

    # ===== 示例3：和设置大小一起使用 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    子窗口模块.设置最小大小(窗口, 300, 200)
    print("设置大小:", 子窗口模块.设置大小(窗口, "360x240"))
    父窗口.destroy()

    # ===== 示例4：边界情况，宽度小于等于 0 返回 False =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最小大小(窗口, 0, 200))
    父窗口.destroy()

    # ===== 示例5：异常情况，子窗口对象无效返回 False =====
    print("结果:", 子窗口模块.设置最小大小(None, 300, 200))

    # ===== 示例6：应用场景-防止设置窗口缩得太小 =====
    父窗口 = 父窗口模块.创建("主窗口", "500x350")
    设置窗口 = 子窗口模块.创建(父窗口, "设置", "420x280")
    子窗口模块.设置最小大小(设置窗口, 360, 240)
    print("最小大小已设置")
    父窗口.destroy()
