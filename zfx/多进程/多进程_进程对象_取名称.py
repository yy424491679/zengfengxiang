import multiprocessing


def 多进程_进程对象_取名称():
    """功能说明:
        返回当前进程的名称。

    返回：
        - 当前进程的名称 (字符串)
        - 如果获取失败，返回 None
    """
    try:
        return multiprocessing.current_process().name
    except Exception:
        return None


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import patch

    with patch.object(multiprocessing, "current_process") as 当前:
        print("示例1：主进程")
        当前.return_value = SimpleNamespace(name="MainProcess")
        print(多进程_进程对象_取名称())

        print("示例2：工作进程")
        当前.return_value.name = "Worker-1"
        print(多进程_进程对象_取名称())

        print("示例3：自定义中文名称")
        当前.return_value.name = "日报作业"
        print(多进程_进程对象_取名称())

        print("示例4：空名称")
        当前.return_value.name = ""
        print(repr(多进程_进程对象_取名称()))

        print("示例5：查询异常")
        当前.side_effect = RuntimeError("模拟失败")
        print(多进程_进程对象_取名称())

        print("示例6：应用场景：给日志加上作业来源")
        当前.side_effect = None
        当前.return_value.name = "账单导出"
        print(f"[{多进程_进程对象_取名称()}] 已完成")
