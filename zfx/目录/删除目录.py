import shutil
from pathlib import Path


def 删除目录(目录路径: str) -> bool:
    """删除指定目录及其全部内容。

    功能说明:
        - 仅当目标路径存在且为目录时才执行删除。
        - 目录不存在、路径不是目录或删除失败时，返回 False。
        - 删除成功后返回 True。

    Args:
        目录路径 (str): 要删除的目录路径。

    Returns:
        bool: 删除成功返回 True；失败返回 False。

    Notes:
        说明：
            相对路径以当前工作目录为起点。空字符串返回 False，显式传入 "." 指向工作目录。
    """
    try:
        if 目录路径 == "":
            return False
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return False

        shutil.rmtree(目录对象)
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：处理指定目录")
        样本 = 根目录 / "草稿"
        样本.mkdir()
        print(删除目录(样本))

        print("示例2：再次处理相同目录")
        print(删除目录(样本))

        print("示例3：传入缺少父目录的路径")
        print(删除目录(根目录 / "未建" / "下层"))

        print("示例4：传入文件而非目录")
        记录 = 根目录 / "记录.txt"
        记录.touch()
        print(删除目录(记录))

        print("示例5：处理多层目录")
        层 = 根目录 / "整理" / "第二层"
        层.mkdir(parents=True)
        (层 / "临时单.txt").touch()
        print(删除目录(层.parent))

        print("示例6：应用场景：按项目整理临时工作区")
        for 项目 in ("早班", "晚班"):
            工作区 = 根目录 / 项目
            工作区.mkdir()
            (工作区 / "临时.txt").touch()
            print(项目, 删除目录(工作区))
