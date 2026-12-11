from __future__ import annotations


def _整理鼠标事件(鼠标事件: str) -> str:
    """把窗口使用的中文鼠标动作名称转换成 Tk 的事件字符串。

    功能说明:
        例如将“左键点击”转换成 <Button-1>。Tk 事件串和未识别的名称保留去除首尾空白后的文字。

    Args:
        鼠标事件 (str): 点击动作的中文名称或 Tk 事件串。

    Returns:
        str: 可用于窗口绑定的 Tk 事件字符串。
    """
    文本 = str(鼠标事件).strip()
    映射 = {
        "左键点击": "<Button-1>",
        "中键点击": "<Button-2>",
        "右键点击": "<Button-3>",
        "左键双击": "<Double-Button-1>",
        "右键双击": "<Double-Button-3>",
        "鼠标移动": "<Motion>",
        "进入窗口": "<Enter>",
        "离开窗口": "<Leave>",
    }
    if 文本 in 映射:
        return 映射[文本]
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    return 文本


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理鼠标事件("左键点击"))

    # 示例2：换一种合法写法
    print(_整理鼠标事件("鼠标移动"))

    # 示例3：检查另一组输入
    print(_整理鼠标事件("<Enter>"))

    # 示例4：检查边界值
    print(_整理鼠标事件(""))

    # 示例5：检查特殊输入
    print(_整理鼠标事件("自定义动作"))

    # 示例6：应用场景，整理界面配置
    print({_整理鼠标事件(动作): 用途 for 动作, 用途 in [("右键点击","菜单"),("进入窗口","提示")]})
