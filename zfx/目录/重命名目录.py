from pathlib import Path


def 重命名目录(目录路径: str, 新目录名称: str) -> bool:
    """重命名指定目录，但保持其父目录位置不变。

    功能说明:
        - 仅修改目录名称，不改变目录所在层级。
        - 当源目录不存在、不是目录或新名称无效时返回 False。
        - 当同级目录下已存在同名目录时返回 False。
        - 重命名成功返回 True。

    Args:
        目录路径 (str): 要重命名的目录路径。
        新目录名称 (str): 新的目录名称，不应包含路径。

    Returns:
        bool: 重命名成功返回 True；失败返回 False。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return False

        新目录名称 = 新目录名称.strip()
        if not 新目录名称:
            return False
        if Path(新目录名称).name != 新目录名称:
            return False

        新目录路径 = 目录对象.parent / 新目录名称
        if 新目录路径.exists():
            return False

        目录对象.rename(新目录路径)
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
        print(重命名目录(源, "归档"))

        print("示例2：源目录为空")
        空 = 根目录 / "空"
        空.mkdir()
        print(重命名目录(空, "空备份"))

        print("示例3：源目录不存在")
        print(重命名目录(根目录 / "缺失", "缺失备份"))

        print("示例4：传入普通文件")
        普通文件 = 根目录 / "记录.txt"
        普通文件.touch()
        print(重命名目录(普通文件, "文件副本"))

        print("示例5：已有同名目标")
        待处理 = 根目录 / "待处理"
        待处理.mkdir()
        print(重命名目录(待处理, "归档"))

        print("示例6：应用场景：按月份处理两份报告")
        for 月 in ("六月", "七月"):
            月目录 = 根目录 / 月
            月目录.mkdir()
            (月目录 / "日报.csv").touch()
            目标名 = 月 + "-已归档"
            print(月, 重命名目录(月目录, 目标名))
