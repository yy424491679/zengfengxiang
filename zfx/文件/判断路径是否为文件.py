import os


def 判断路径是否为文件(文件完整路径):
    """判断指定路径是否为文件。

    功能说明:
        检查给定路径当前是否指向文件，传入目录或不存在的路径时返回 False。

    Args:
        文件完整路径 (str | os.PathLike[str]): 要检查的路径。

    Returns:
        bool: 是文件时返回 ``True``，否则返回 ``False``。
    """
    try:
        return os.path.isfile(文件完整路径)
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
        print("示例1：查看订单文件")
        print(判断路径是否为文件(文件))

        print("示例2：传入普通路径字符串")
        print(判断路径是否为文件(str(文件)))

        print("示例3：检查空文件")
        print(判断路径是否为文件(空文件))

        print("示例4：检查尚未生成的文件")
        print(判断路径是否为文件(缺失))

        print("示例5：查看有多层扩展名的归档路径")
        print(判断路径是否为文件(根目录 / "数据.tar.gz"))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 判断路径是否为文件(待查)
            print(待查.name, 结果)
