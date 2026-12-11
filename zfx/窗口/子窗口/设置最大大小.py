from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int], int]


def 设置最大大小(子窗口对象: Any, 大小: 窗口大小类型, 高度: Optional[int] = None) -> bool:
    """
    功能说明:
        设置子窗口允许放大的最大宽度和最大高度，防止窗口被拖得过大。

    参数:
        子窗口对象:
            由 子窗口.创建() 创建出来的子窗口对象。
        大小:
            最大大小，可以写成 "900x600"、(900, 600)，也兼容旧写法中的宽度。
        高度:
            兼容旧写法，和宽度分开传入时使用，例如 设置最大大小(窗口, 900, 600)。

    返回:
        设置成功返回 True，失败返回 False。
    """
    try:
        解析结果 = _解析窗口大小(大小, 高度)
        if 解析结果 is None:
            return False
        宽度, 高度值 = 解析结果
        子窗口对象.maxsize(宽度, 高度值)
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

    # ===== 示例1：设置最大大小 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最大大小(窗口, 900, 600))
    父窗口.destroy()

    # ===== 示例2：字符串数字也可以设置 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最大大小(窗口, "800", "500"))
    父窗口.destroy()

    # ===== 示例3：和设置大小一起使用 =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    子窗口模块.设置最大大小(窗口, 900, 600)
    print("设置大小:", 子窗口模块.设置大小(窗口, "700x420"))
    父窗口.destroy()

    # ===== 示例4：边界情况，高度小于等于 0 返回 False =====
    父窗口 = 父窗口模块.创建("父窗口", "500x350")
    窗口 = 子窗口模块.创建(父窗口)
    print("结果:", 子窗口模块.设置最大大小(窗口, 900, 0))
    父窗口.destroy()

    # ===== 示例5：异常情况，子窗口对象无效返回 False =====
    print("结果:", 子窗口模块.设置最大大小(None, 900, 600))

    # ===== 示例6：应用场景-限制日志窗口最大尺寸 =====
    父窗口 = 父窗口模块.创建("主窗口", "500x350")
    日志窗口 = 子窗口模块.创建(父窗口, "日志", "600x360")
    子窗口模块.设置最大大小(日志窗口, 1000, 700)
    print("最大大小已设置")
    父窗口.destroy()
