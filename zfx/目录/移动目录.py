import shutil
from pathlib import Path


def 移动目录(源目录路径: str, 目标目录路径: str) -> bool:
    """将指定目录移动到目标路径。

    功能说明:
        - 会将源目录整体移动到目标路径。
        - 当源目录不存在或不是目录时返回 False。
        - 当目标路径已存在时返回 False，避免覆盖已有内容。
        - 移动成功返回 True。

    Args:
        源目录路径 (str): 要移动的源目录路径。
        目标目录路径 (str): 移动后的目标目录路径。

    Returns:
        bool: 移动成功返回 True；失败返回 False。
    """
    try:
        源目录 = Path(源目录路径)
        目标目录 = Path(目标目录路径)

        if not 源目录.exists() or not 源目录.is_dir():
            return False
        if 目标目录.exists():
            return False

        shutil.move(str(源目录), str(目标目录))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：处理一个普通目录")
        源 = 根目录 / "本月"
        源.mkdir()
        (源 / "订单.csv").touch()
        print(移动目录(源, 根目录 / "归档"))

        print("示例2：源目录为空")
        空 = 根目录 / "空"
        空.mkdir()
        print(移动目录(空, 根目录 / "空备份"))

        print("示例3：源目录不存在")
        print(移动目录(根目录 / "缺失", 根目录 / "缺失备份"))

        print("示例4：传入普通文件")
        普通文件 = 根目录 / "记录.txt"
        普通文件.touch()
        print(移动目录(普通文件, 根目录 / "文件副本"))

        print("示例5：已有同名目标")
        待处理 = 根目录 / "待处理"
        待处理.mkdir()
        print(移动目录(待处理, 根目录 / "归档"))

        print("示例6：应用场景：按月份处理两份报告")
        for 月 in ("六月", "七月"):
            月目录 = 根目录 / 月
            月目录.mkdir()
            (月目录 / "日报.csv").touch()
            目标名 = 月 + "-已归档"
            print(月, 移动目录(月目录, 根目录 / 目标名))
