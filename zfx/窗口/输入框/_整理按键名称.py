from __future__ import annotations


def _整理按键名称(按键名称: str) -> str:
    """将按键名称整理成 Tk 能识别的事件文本。

    功能说明:
        将按键名称整理成 Tk 能识别的事件文本，例如把 a 转成按下 a 的事件。

    Args:
        按键名称 (str): 按键名称或已有的 Tk 事件串，例如 a、Return、<Escape>。

    Returns:
        str: 可传给 Tk 的按键事件字符串。
    """
    文本 = str(按键名称).strip()
    if 文本.startswith("<") and 文本.endswith(">"):
        return 文本
    if len(文本) == 1:
        return f"<KeyPress-{文本}>"
    return f"<{文本}>"


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理按键名称("a"))

    # 示例2：换一种合法写法
    print(_整理按键名称("Return"))

    # 示例3：检查另一组输入
    print(_整理按键名称("<Escape>"))

    # 示例4：检查边界值
    print(_整理按键名称(""))

    # 示例5：检查特殊输入
    print(_整理按键名称(" 未知键 "))

    # 示例6：应用场景，整理界面配置
    快捷键 = {_整理按键名称(键): 动作 for 键, 动作 in [("s","保存"),("Return","提交")]}
    print(快捷键)
