import ctypes


def 是否为管理员():
    """判断当前程序是否以管理员权限运行。

    功能说明:
        - 这个函数用于检查当前 Python 进程是不是以管理员身份启动的。
        - 它适合在执行改 DNS、清空回收站、安装服务等需要高权限的操作前先做判断。
        - 如果检测失败，函数会返回 ``False``，这样整体流程更安全。

    Returns:
        bool: 是管理员时返回 ``True``；否则返回 ``False``。
    """
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(ctypes, "windll", Mock(), create=True) as 系统库:
        print("示例1：管理员账户")
        系统库.shell32.IsUserAnAdmin.return_value = 1
        print(是否为管理员())

        print("示例2：普通账户")
        系统库.shell32.IsUserAnAdmin.return_value = 0
        print(是否为管理员())

        print("示例3：系统返回其他非零值")
        系统库.shell32.IsUserAnAdmin.return_value = 2
        print(是否为管理员())

        print("示例4：接口不存在")
        系统库.shell32.IsUserAnAdmin.side_effect = AttributeError()
        print(是否为管理员())

        print("示例5：查询失败")
        系统库.shell32.IsUserAnAdmin.side_effect = PermissionError()
        print(是否为管理员())

        print("示例6：应用场景：根据权限选择可用的菜单")
        系统库.shell32.IsUserAnAdmin.side_effect = None
        系统库.shell32.IsUserAnAdmin.return_value = 0
        print("显示管理菜单" if 是否为管理员() else "显示普通菜单")
