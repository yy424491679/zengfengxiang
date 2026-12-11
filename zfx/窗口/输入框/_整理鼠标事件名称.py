from __future__ import annotations


def _整理鼠标事件名称(鼠标事件名称: str) -> str:
    """功能说明:
        把常见中文鼠标操作名称换成 Tk 的事件文本，并保留传入的原始事件格式。
    """
    文本 = str(鼠标事件名称).strip()
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    映射 = {
        "移入": "<Enter>",
        "鼠标移入": "<Enter>",
        "移出": "<Leave>",
        "鼠标移出": "<Leave>",
        "左键": "<Button-1>",
        "左键单击": "<Button-1>",
        "右键": "<Button-3>",
        "右键单击": "<Button-3>",
        "中键": "<Button-2>",
        "中键单击": "<Button-2>",
        "双击": "<Double-Button-1>",
        "左键双击": "<Double-Button-1>",
        "移动": "<Motion>",
        "鼠标移动": "<Motion>",
    }
    return 映射.get(文本, 文本)


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理鼠标事件名称("左键"))

    # 示例2：换一种合法写法
    print(_整理鼠标事件名称("移动"))

    # 示例3：检查另一组输入
    print(_整理鼠标事件名称("<Button-1>"))

    # 示例4：检查边界值
    print(_整理鼠标事件名称(""))

    # 示例5：检查特殊输入
    print(_整理鼠标事件名称("自定义动作"))

    # 示例6：应用场景，整理界面配置
    动作表 = {_整理鼠标事件名称(键): 名称 for 键, 名称 in [("左键","选择"),("移动","预览")]}
    print(动作表)
