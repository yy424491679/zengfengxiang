import platform


def 取操作系统类别():
    """获取当前操作系统的类别说明。

    功能说明:
        - 这个函数用于判断当前脚本运行在哪一类操作系统上。
        - 它适合在做系统兼容判断、命令分支处理、环境展示时直接调用。
        - 返回值尽量使用新手容易理解的文本，比如 ``Windows 10``、``Linux``、``macOS``。

    Returns:
        str: 成功时返回操作系统类别字符串；失败时返回 ``"未知版本"``。
    """
    try:
        系统名称 = platform.system()
        版本 = platform.release()

        if 系统名称 == "Windows":
            return f"Windows {版本}".strip()
        if 系统名称 == "Darwin":
            return "macOS"
        if 系统名称 == "Linux":
            return "Linux"
        if 系统名称:
            return 系统名称
        return "未知版本"
    except Exception:
        return "未知版本"


if __name__ == "__main__":
    from unittest.mock import patch

    with patch.object(platform, "system") as 系统名, patch.object(platform, "release", return_value="11"):
        print("示例1：Windows 与版本号")
        系统名.return_value = "Windows"
        print(取操作系统类别())

        print("示例2：Linux")
        系统名.return_value = "Linux"
        print(取操作系统类别())

        print("示例3：macOS")
        系统名.return_value = "Darwin"
        print(取操作系统类别())

        print("示例4：未报告类别")
        系统名.return_value = ""
        print(取操作系统类别())

        print("示例5：查询失败")
        系统名.side_effect = OSError("模拟失败")
        print(取操作系统类别())

        print("示例6：应用场景：给安装指引选择提示文字")
        系统名.side_effect = None
        系统名.return_value = "Windows"
        类别 = 取操作系统类别()
        print("显示 Windows 指引" if 类别.startswith("Windows") else 类别)
