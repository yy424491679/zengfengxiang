import multiprocessing
import os


def 取当前进程信息():
    """获取正在运行此函数的进程身份，便于区分主进程和工作进程的日志。

    功能说明:
        获取正在运行此函数的进程身份，便于区分主进程和工作进程的日志。

    Returns:
        dict[str, int | str | bool]: 返回含 PID、父PID、名称、守护进程 的字典。PID 与父PID 为系统进程号，名称和守护进程取自 multiprocessing.current_process()。该函数不查询其他进程。
    """
    当前 = multiprocessing.current_process()
    return {"PID": os.getpid(), "父PID": os.getppid(), "名称": 当前.name, "守护进程": 当前.daemon}


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    from unittest.mock import patch
    multiprocessing.freeze_support()

    print("示例1：取得身份字典")
    print(取当前进程信息())

    print("示例2：只记录进程号")
    print(取当前进程信息()["PID"])

    print("示例3：查看父进程号")
    print(取当前进程信息()["父PID"])

    print("示例4：查看进程名称与守护标记")
    信息 = 取当前进程信息()
    print(信息["名称"], 信息["守护进程"])

    print("示例5：系统无法提供进程号时捕获异常")
    with patch.object(os, "getpid", side_effect=OSError("模拟读取失败")):
        try:
            取当前进程信息()
        except OSError as 错误:
            print(错误)

    print("示例6：给工作进程的日志补充身份并验证父子关系")
    上下文 = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=1, mp_context=上下文) as 池:
        工作进程 = 池.submit(取当前进程信息).result()
    主进程 = 取当前进程信息()
    print(工作进程["名称"], 工作进程["PID"], "由主进程启动", 工作进程["父PID"] == 主进程["PID"])
