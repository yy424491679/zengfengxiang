def 页面_按键(页面, 键值: str, 选择器: str = None):
    """在页面或指定元素上模拟按键操作。

    功能说明:
        在页面或指定元素上模拟按键操作。

    Args:
        页面 (playwright.sync_api.Page): Playwright 的页面对象。
        键值 (str): 字符串，按键名称或键代码。
            常见示例：
            "Enter"       → 回车
            "Tab"         → Tab 键
            "Escape"      → Esc 键
            "ArrowUp"     → 方向上
            "ArrowDown"   → 方向下
            "F5"          → 刷新
            "Control+A"   → Ctrl+A
            "KeyA"        → A 键
            "Digit1"      → 数字 1 键
        选择器 (str): 可选。传入时表示对某个元素触发按键。
            不传时表示对当前焦点（页面.keyboard）触发。

    Returns:
        bool: True 表示成功；False 表示失败，并打印异常信息。

    Examples:
        页面_按键(页面, "Enter")                   # 在当前焦点按回车
        页面_按键(页面, "Enter", "input[name='q']") # 在搜索框按回车
        页面_按键(页面, "Control+A")                # Ctrl+A 全选
    """
    try:
        if 选择器:
            页面.press(选择器, 键值)
        else:
            页面.keyboard.press(键值)
        return True
    except Exception as e:
        print("按键操作失败：", e)
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_按键(页面, "Enter"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_按键(页面, "Escape"))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_按键(页面, "Enter", "#search"))

    # 示例4：页面对象不可用
    print(页面_按键(None, "Enter"))

    # 示例5：浏览器执行时报告错误
    页面.keyboard.press.side_effect = RuntimeError("模拟页面失效")
    print(页面_按键(页面, "Enter"))

    # 示例6：从页面操作结果决定下一步
    页面.keyboard.press.side_effect = None
    if 页面_按键(页面, "Enter", "#search"):
        print("点击搜索框后提交", 页面.press.call_args)
