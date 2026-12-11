import pyperclip


def 取剪辑版内容():
    """获取当前系统剪贴板中的文本内容。

    功能说明:
        - 这个函数用于读取当前系统剪贴板里的文本内容。
        - 它适合做复制结果检查、自动化流程取值、临时文本读取这类场景。
        - 如果读取失败，函数会返回 ``None``，这样你可以先判断再继续使用。

    返回值
        成功时返回剪贴板中的文本；失败时返回 ``None``。
    """
    try:
        return pyperclip.paste()
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-直接读取当前剪贴板 =====")
    print("结果:", 取剪辑版内容())

    print("\n===== 示例2：基础用法-先放入文本再读取 =====")
    pyperclip.copy("你好，ZFX")
    print("结果:", 取剪辑版内容())

    print("\n===== 示例3：边界情况-放入空字符串后读取 =====")
    pyperclip.copy("")
    print("结果:", 取剪辑版内容())

    print("\n===== 示例4：边界情况-查看返回值类型 =====")
    pyperclip.copy("123")
    结果 = 取剪辑版内容()
    print("结果:", 结果, "类型:", type(结果).__name__ if 结果 is not None else None)

    print("\n===== 示例5：异常情况-函数获取失败时会返回None =====")
    print("结果:", 取剪辑版内容())

    print("\n===== 示例6：应用场景-把复制的订单号整理到日志里 =====")
    pyperclip.copy("ORDER-20260327-001")
    日志内容 = {
        "操作": "读取复制的订单号",
        "订单号": 取剪辑版内容(),
    }
    print("结果:", 日志内容)
