import os


def 删除文件(文件完整路径):
    """删除指定文件。

    功能说明:
        删除路径对应的单个文件；目录、缺失的文件或没有操作权限时返回 False。

    Args:
        文件完整路径 (str | os.PathLike[str]): 要删除的文件完整路径。

    Returns:
        bool: 删除成功时返回 ``True``，否则返回 ``False``。
    """
    try:
        if os.path.exists(文件完整路径):
            os.remove(文件完整路径)
            return True
        return False
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        文件 = 根目录 / "订单.txt"
        文件.write_text("已付款\n", encoding="utf-8")
        空文件 = 根目录 / "空.txt"
        空文件.touch()
        缺失 = 根目录 / "不存在.txt"
        print("示例1：删除临时订单")
        print(删除文件(文件))

        print("示例2：同一路径重复删除")
        print(删除文件(文件))

        print("示例3：删除空文件")
        print(删除文件(空文件))

        print("示例4：文件不存在")
        print(删除文件(缺失))

        print("示例5：传入目录时检查返回值")
        print(删除文件(根目录))

        print("示例6：应用场景：只清理本次演示的缓存")
        for 名称 in ("一.cache", "二.cache"):
            (根目录 / 名称).touch()
        for 缓存 in sorted(根目录.glob("*.cache")):
            print(缓存.name, 删除文件(缓存))
