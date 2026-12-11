from __future__ import annotations

from typing import Any, Optional, Sequence, Tuple, Union


窗口大小类型 = Union[str, Sequence[int]]


def 设置大小(子窗口对象: Any, 大小: 窗口大小类型) -> bool:
    """
    功能说明:
        设置子窗口的宽度和高度，适合在程序运行过程中动态调整设置窗口、详情窗口等子窗口大小。

    参数:
        子窗口对象:
            由 子窗口.创建() 创建出来的子窗口对象。
        大小:
            子窗口大小，可以写成 "400x300"，也可以写成 (400, 300)。

    返回:
        设置成功返回 True。
        设置失败返回 False。
    """
    try:
        宽高 = _解析窗口大小(大小)
        if 宽高 is None:
            return False
        宽度, 高度 = 宽高
        子窗口对象.geometry(f"{宽度}x{高度}")
        return True
    except Exception:
        return False


def _解析窗口大小(大小: 窗口大小类型) -> Optional[Tuple[int, int]]:
    try:
        if isinstance(大小, str):
            标准大小 = 大小.lower().replace(" ", "")
            if "x" not in 标准大小:
                return None
            宽度文本, 高度文本 = 标准大小.split("x", 1)
            宽度 = int(宽度文本)
            高度 = int(高度文本)
        elif isinstance(大小, Sequence) and len(大小) == 2:
            宽度 = int(大小[0])
            高度 = int(大小[1])
        else:
            return None

        if 宽度 <= 0 or 高度 <= 0:
            return None
        return 宽度, 高度
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 子窗口 as 子窗口模块, 父窗口 as 父窗口模块
    # ===== 示例1：基础用法，用字符串设置子窗口大小 =====
    父窗口 = 父窗口模块.创建()
    子窗口 = 子窗口模块.创建(父窗口)
    print(子窗口模块.设置大小(子窗口, "400x300"))

    # ===== 示例2：用元组设置子窗口大小 =====
    父窗口 = 父窗口模块.创建()
    子窗口 = 子窗口模块.创建(父窗口)
    print(子窗口模块.设置大小(子窗口, (500, 350)))

    # ===== 示例3：字符串里面有空格也可以识别 =====
    父窗口 = 父窗口模块.创建()
    子窗口 = 子窗口模块.创建(父窗口)
    print(子窗口模块.设置大小(子窗口, " 600 x 400 "))

    # ===== 示例4：边界情况，大小格式错误会返回 False =====
    父窗口 = 父窗口模块.创建()
    子窗口 = 子窗口模块.创建(父窗口)
    print(子窗口模块.设置大小(子窗口, "abc"))

    # ===== 示例5：异常情况，子窗口对象无效会返回 False =====
    print(子窗口模块.设置大小(None, "300x200"))

    # ===== 示例6：稍复杂场景，根据模式调整子窗口大小 =====
    父窗口 = 父窗口模块.创建("主窗口", "500x350")
    子窗口 = 子窗口模块.创建(父窗口, "编辑模式", "300x200")
    print(子窗口模块.设置大小(子窗口, "800x500"))
