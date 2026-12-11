import platform


def 取操作系统类别():
    """获取当前操作系统的类别说明。

    功能说明:
        - 这个函数用于判断当前脚本运行在哪一类操作系统上。
        - 它适合在做系统兼容判断、命令分支处理、环境展示时直接调用。
        - 返回值尽量使用新手容易理解的文本，比如 ``Windows 10``、``Linux``、``macOS``。

    返回值
        成功时返回操作系统类别字符串；失败时返回 ``"未知版本"``。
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
    print("===== 示例1：基础用法-直接获取操作系统类别 =====")
    print("结果:", 取操作系统类别())

    print("\n===== 示例2：基础用法-用于打印运行环境 =====")
    环境说明 = "当前运行环境：" + 取操作系统类别()
    print("结果:", 环境说明)

    print("\n===== 示例3：边界情况-判断是否为Windows =====")
    结果 = 取操作系统类别()
    print("结果:", 结果.startswith("Windows"))

    print("\n===== 示例4：边界情况-判断是否为Linux或macOS =====")
    结果 = 取操作系统类别()
    print("结果:", 结果 in ("Linux", "macOS"))

    print("\n===== 示例5：异常情况-函数失败时会返回未知版本 =====")
    print("结果:", 取操作系统类别())

    print("\n===== 示例6：应用场景-根据系统类别选择不同处理分支 =====")
    系统类别 = 取操作系统类别()
    if 系统类别.startswith("Windows"):
        处理方式 = "使用 Windows 命令"
    elif 系统类别 == "Linux":
        处理方式 = "使用 Linux 命令"
    elif 系统类别 == "macOS":
        处理方式 = "使用 macOS 命令"
    else:
        处理方式 = "使用通用处理方式"
    print("结果:", {"系统类别": 系统类别, "处理方式": 处理方式})
