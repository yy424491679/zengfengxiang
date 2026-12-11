from typing import SupportsFloat, Optional
import math


def 坐标_向量长度(
    dx: SupportsFloat,
    dy: SupportsFloat,
    dz: SupportsFloat | None = None,
) -> Optional[float]:
    """计算向量的长度（支持二维与三维向量）。

    功能说明:
        - 输入为向量分量 (dx, dy) 或 (dx, dy, dz)。
        - 若 dz 缺失，则计算二维向量长度。
        - 所有输入会尝试转换为 float；若任意值无法转换，则返回 None。
        - 本函数不抛出异常，作为底层数学/坐标工具函数安全可靠。

    Args:
        dx (SupportsFloat): 向量在 X 轴方向的分量。
        dy (SupportsFloat): 向量在 Y 轴方向的分量。
        dz (SupportsFloat | None): 向量在 Z 轴方向的分量，可选。

    Returns:
        Optional[float]: 成功返回向量长度（float），失败返回 None。

    Notes:
        - 二维长度公式：sqrt(dx^2 + dy^2)
        - 三维长度公式：sqrt(dx^2 + dy^2 + dz^2)
        - 向量长度总是返回非负数。
    """
    try:
        dx_f = float(dx)
        dy_f = float(dy)

        if dz is not None:
            dz_f = float(dz)
            return math.sqrt(dx_f**2 + dy_f**2 + dz_f**2)

        return math.sqrt(dx_f**2 + dy_f**2)

    except Exception:
        return None


if __name__ == "__main__":
    print("示例1 · 二维位移")
    print(坐标_向量长度(3, 4))

    print("示例2 · 零向量")
    print(坐标_向量长度(0, 0))

    print("示例3 · 向左上方的位移")
    print(坐标_向量长度(-3, 4))

    print("示例4 · 三维位移")
    print(坐标_向量长度(1, 2, 2))

    print("示例5 · 无效坐标")
    print(坐标_向量长度("无", 4))

    print("示例6 · 应用场景：整理路线各段的位移")
    路线 = [(0, 0), (3, 4), (3, 9)]
    for 起点, 终点 in zip(路线, 路线[1:]):
        dx, dy = 终点[0] - 起点[0], 终点[1] - 起点[1]
        print(起点, "到", 终点, 坐标_向量长度(dx, dy))
