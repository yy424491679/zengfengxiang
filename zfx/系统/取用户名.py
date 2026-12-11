import getpass


def 取用户名():
    """获取当前系统登录用户名。

    功能说明:
        - 这个函数用于读取当前系统账号的用户名。
        - 它适合在日志记录、生成用户目录路径、显示当前操作者时直接调用。
        - 如果系统没有成功返回用户名，函数会返回 ``None`` 作为兜底结果。

    Returns:
        str | None: 成功时返回用户名字符串；失败时返回 ``None``。
    """
    try:
        return getpass.getuser()
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(getpass, "getuser") as 查询:
        print("示例1：普通用户名")
        查询.return_value = "worker"
        print(取用户名())

        print("示例2：中文用户名")
        查询.return_value = "早班"
        print(取用户名())

        print("示例3：带空格")
        查询.return_value = "Demo User"
        print(取用户名())

        print("示例4：空字符串")
        查询.return_value = ""
        print(取用户名())

        print("示例5：查询失败")
        查询.side_effect = OSError("模拟失败")
        print(取用户名())

        print("示例6：应用场景：给报表标注责任人")
        查询.side_effect = None
        查询.return_value = "report-user"
        print({"生成者": 取用户名() or "未登记"})
