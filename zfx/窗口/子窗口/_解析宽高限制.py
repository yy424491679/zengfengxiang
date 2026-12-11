from __future__ import annotations
from typing import Optional, Sequence, Tuple, Union

窗口大小类型 = Union[str, Sequence[int], int]


def _解析窗口大小(大小: 窗口大小类型, 高度: Optional[int] = None) -> Optional[Tuple[int, int]]:
    """把尺寸字符串或宽高序列转换成正整数宽高。

    功能说明:
        把尺寸字符串或宽高序列转换成正整数宽高，遇到无法使用的尺寸时返回 None。

    Args:
        大小 (str | Sequence[int] | int): 宽高字符串或宽高序列。也可以传入宽度，并用高度参数指定高度。
        高度 (int | None): 单独传入的像素高度。传入时，大小参数作为宽度。 默认值为 None。

    Returns:
        tuple[int, int] | None: 有效时返回 (宽度, 高度)，无法解析或尺寸非正时返回 None。
    """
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
    # 示例1：查看常规结果
    print(_解析窗口大小("640x480"))

    # 示例2：换一种合法写法
    print(_解析窗口大小((800,600)))

    # 示例3：检查另一组输入
    print(_解析窗口大小(" 320 X 200 "))

    # 示例4：检查边界值
    print(_解析窗口大小((0, 200)))

    # 示例5：检查特殊输入
    print(_解析窗口大小("大窗口"))

    # 示例6：应用场景，整理界面配置
    可用尺寸 = [_解析窗口大小(值) for 值 in ["320x240", "错误", (800, 600)]]
    print([尺寸 for 尺寸 in 可用尺寸 if 尺寸])
