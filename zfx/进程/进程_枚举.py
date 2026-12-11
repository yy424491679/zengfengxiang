import psutil


def 进程_枚举() -> dict[str, list[int]]:
    """
    枚举系统中全部运行中的进程，并按进程名分组返回 PID 列表。

    功能说明:
        - 返回结果字典的键为进程名，值为该名称对应的 PID 列表。
        - 当读取失败时返回空字典。

    返回值
        dict[str, list[int]]: 成功返回进程分组结果；失败返回空字典。
    """
    try:
        结果: dict[str, list[int]] = {}
        for 进程对象 in psutil.process_iter(['pid', 'name']):
            进程名 = 进程对象.info['name']
            pid = 进程对象.info['pid']
            if not 进程名:
                continue
            结果.setdefault(进程名, []).append(int(pid))
        return 结果
    except Exception:
        return {}


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    with patch.object(psutil, "process_iter", return_value=[进程]) as 枚举:
        print("示例1：查看一条记录")
        print(进程_枚举())

        print("示例2：空进程列表")
        枚举.return_value = []
        print(进程_枚举())

        print("示例3：两份同名作业")
        另一个 = Mock(info={"pid": 126, "name": "report.exe"})
        枚举.return_value = [进程, 另一个]
        print(进程_枚举())

        print("示例4：未记录进程名")
        枚举.return_value = [Mock(info={"pid": 127, "name": None})]
        print(进程_枚举())

        print("示例5：模拟读取失败")
        枚举.side_effect = OSError("模拟失败")
        print(进程_枚举())

        print("示例6：应用场景：核对日报作业是否已启动")
        枚举.side_effect = None
        枚举.return_value = [进程]
        清单 = 进程_枚举()
        print("日报已启动" if "report.exe" in 清单 else "日报未启动")
