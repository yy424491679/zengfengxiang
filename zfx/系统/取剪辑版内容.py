import pyperclip


def 取剪辑版内容():
    """获取当前系统剪贴板中的文本内容。

    功能说明:
        - 这个函数用于读取当前系统剪贴板里的文本内容。
        - 它适合做复制结果检查、自动化流程取值、临时文本读取这类场景。
        - 如果读取失败，函数会返回 ``None``，这样你可以先判断再继续使用。

    Returns:
        str | None: 成功时返回剪贴板中的文本；失败时返回 ``None``。
    """
    try:
        return pyperclip.paste()
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(pyperclip, "paste") as 粘贴:
        print("示例1：普通文本")
        粘贴.return_value = "order"
        print(取剪辑版内容())

        print("示例2：中文文本")
        粘贴.return_value = "订单"
        print(取剪辑版内容())

        print("示例3：空内容")
        粘贴.return_value = ""
        print(取剪辑版内容())

        print("示例4：保留换行")
        粘贴.return_value = "早班\n晚班"
        print(取剪辑版内容())

        print("示例5：当前无法读取")
        粘贴.side_effect = RuntimeError("模拟占用")
        print(取剪辑版内容())

        print("示例6：应用场景：读取订单编号供下一步校验")
        粘贴.side_effect = None
        粘贴.return_value = "ORD-12"
        编号 = 取剪辑版内容()
        print({"订单记录": 编号} if 编号 else "没有可用编号")
