import os
from pathlib import Path


def 取运行目录(是否添加末尾斜杠: bool = False) -> str | None:
    """获取当前程序运行时的工作目录。

    功能说明:
        - 返回当前进程的工作目录绝对路径。
        - 当“是否添加末尾斜杠”为 True 时，会在路径末尾补上系统分隔符。
        - 获取失败时返回 None。

    Args:
        是否添加末尾斜杠 (bool): 是否在结果末尾补上路径分隔符，默认为 False。

    Returns:
        str | None: 成功返回运行目录绝对路径；失败返回 None。
    """
    try:
        运行目录 = str(Path.cwd())
        if 是否添加末尾斜杠 and not 运行目录.endswith(os.sep):
            return 运行目录 + os.sep
        return 运行目录
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        from unittest.mock import patch
        with patch.object(Path, "cwd", return_value=根目录) as 查询:
            print("示例1：取得当前目录")
            print(取运行目录())

            print("示例2：指定不追加分隔符")
            print(取运行目录(False))

            print("示例3：添加末尾分隔符")
            print(取运行目录(True))

            print("示例4：模拟根目录")
            查询.return_value = Path(根目录.anchor)
            print(取运行目录(True))

            print("示例5：无法获取工作目录")
            查询.side_effect = OSError("模拟失败")
            print(取运行目录())

            print("示例6：应用场景：生成配置文件路径")
            查询.side_effect = None
            查询.return_value = 根目录
            print(Path(取运行目录()) / "设置.ini")
