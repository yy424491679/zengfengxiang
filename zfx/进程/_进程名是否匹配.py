


def _进程名是否匹配(目标进程名: str | None, 输入进程名: str, 区分大小写: bool) -> bool:
    """功能说明:
        判断两个进程名是否匹配，可以指定是否区分大小写。
    """
    if not 目标进程名:
        return False
    if 区分大小写:
        return 目标进程名 == 输入进程名
    return 目标进程名.casefold() == 输入进程名.casefold()


if __name__ == "__main__":
    print("示例1：相同名称")
    print(_进程名是否匹配("report.exe", "report.exe", True))

    print("示例2：忽略大小写")
    print(_进程名是否匹配("Report.exe", "report.exe", False))

    print("示例3：区分大小写")
    print(_进程名是否匹配("Report.exe", "report.exe", True))

    print("示例4：缺少名称")
    print(_进程名是否匹配(None, "report.exe", False))

    print("示例5：不同名称")
    print(_进程名是否匹配("old.exe", "report.exe", False))

    print("示例6：应用场景：从作业清单筛选日报")
    名称列表 = ["Report.exe", "sync.exe", "report.exe"]
    print([名 for 名 in 名称列表 if _进程名是否匹配(名, "report.exe", False)])
