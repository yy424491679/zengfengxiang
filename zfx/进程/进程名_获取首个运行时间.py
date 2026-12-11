
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.进程"

from datetime import datetime
import psutil
from ._进程名是否匹配 import _进程名是否匹配


def 进程名_获取首个运行时间(进程名: str, 区分大小写: bool = False) -> str:
    """获取指定名称进程中最早启动的运行时间。

    功能说明:
        - 默认不区分大小写，例如 "QQ.exe"、"qq.exe"、"QQ.EXE" 都可匹配。
        - 当“区分大小写”为 True 时，会按原始大小写进行完全匹配。
        - 中文进程名会按原字符串正常比较，不会因大小写兼容逻辑报错。
        - 当存在多个同名进程时，会返回其中最早启动的那个时间。
        - 返回时间格式固定为 "YYYY-MM-DD HH:MM:SS"。
        - 参数无效、未找到匹配进程或发生异常时，返回空字符串。

    Args:
        进程名 (str): 要查询的进程名称。
        区分大小写 (bool): 是否区分大小写，默认为 False。

    Returns:
        str: 成功返回最早启动时间；失败返回空字符串。
    """
    try:
        if not isinstance(进程名, str):
            return ''

        进程名 = 进程名.strip()
        if not 进程名:
            return ''

        启动时间列表: list[float] = []
        for 进程对象 in psutil.process_iter(['name']):
            if not _进程名是否匹配(进程对象.info['name'], 进程名, 区分大小写):
                continue
            try:
                启动时间列表.append(float(进程对象.create_time()))
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                continue

        if not 启动时间列表:
            return ''
        return datetime.fromtimestamp(min(启动时间列表)).strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return ''


if __name__ == "__main__":
    from types import SimpleNamespace
    from unittest.mock import Mock, patch

    # 使用模拟的报告进程，示例中的 PID 只用于演示。
    进程 = Mock(pid=125, info={"pid": 125, "name": "report.exe", "exe": "C:/演示/report.exe"})
    进程.name.return_value = "report.exe"
    进程.exe.return_value = "C:/演示/report.exe"
    进程.create_time.return_value = 1735689600
    with patch.object(psutil, "process_iter", return_value=[进程]) as 枚举, patch.object(psutil, "wait_procs", return_value=([进程], [])):
        print("示例1：按完整名称查找")
        print(进程名_获取首个运行时间("report.exe"))

        print("示例2：默认忽略大小写")
        print(进程名_获取首个运行时间("REPORT.EXE"))

        print("示例3：严格区分大小写")
        print(进程名_获取首个运行时间("REPORT.EXE", True))

        print("示例4：名称为空")
        print(进程名_获取首个运行时间(""))

        print("示例5：取不到进程信息")
        枚举.side_effect = psutil.AccessDenied()
        print(进程名_获取首个运行时间("report.exe"))

        print("示例6：应用场景：生成日报和结算任务的检查记录")
        枚举.side_effect = None
        for 名称 in ("report.exe", "close.exe"):
            print(名称, 进程名_获取首个运行时间(名称))
