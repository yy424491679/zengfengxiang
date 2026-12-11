import platform


def 取CPU型号() -> str:
    """获取当前电脑的 CPU 型号文本。

    功能说明:
        - 这个函数用于读取当前电脑 CPU 的型号或处理器名称。
        - 它适合在做系统信息展示、设备登记、运行环境检查时直接调用。
        - 如果系统没有返回明确的 CPU 名称，函数会尽量兜底返回空字符串，而不是报错中断。

    Returns:
        str: 成功时返回 CPU 型号字符串；失败时返回空字符串 ``""``。
    """
    try:
        结果 = platform.processor()
        if isinstance(结果, str):
            return 结果.strip()
        return ""
    except Exception:
        return ""


if __name__ == "__main__":
    from unittest.mock import patch

    with patch.object(platform, "processor") as 读取:
        print("示例1：查看示例处理器")
        读取.return_value = "Demo CPU 4C"
        print(取CPU型号())

        print("示例2：自动去除首尾空格")
        读取.return_value = "  Demo CPU 4C  "
        print(取CPU型号())

        print("示例3：空型号")
        读取.return_value = ""
        print(取CPU型号())

        print("示例4：意外的数据类型")
        读取.return_value = None
        print(取CPU型号())

        print("示例5：系统读取失败")
        读取.side_effect = OSError("模拟失败")
        print(取CPU型号())

        print("示例6：应用场景：生成设备清单中的型号列")
        读取.side_effect = None
        读取.return_value = "Demo CPU 8C"
        print({"型号": 取CPU型号() or "未识别"})
