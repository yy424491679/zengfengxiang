import os


def 取文件名(文件完整路径, 是否包含后缀=True):
    """返回路径中的文件名。

    功能说明:
        只处理路径的最后一段，可以同时去掉最后一个扩展名。

    Args:
        文件完整路径 (str | os.PathLike[str]): 文件完整路径。
        是否包含后缀 (bool): 是否保留文件后缀，默认为 ``True``。

    Returns:
        str | None: 成功时返回文件名字符串；失败时返回 ``None``。
    """
    try:
        文件名 = os.path.basename(文件完整路径)
        if 是否包含后缀:
            return 文件名
        return os.path.splitext(文件名)[0]
    except Exception:
        return None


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
        print(取文件名(文件))

        print("示例2：传入普通路径字符串")
        print(取文件名(str(文件)))

        print("示例3：省略后缀或点号")
        print(取文件名(文件, False))

        print("示例4：处理没有后缀的文件名")
        print(取文件名(根目录 / "README"))

        print("示例5：无效的路径类型")
        print(取文件名(None))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 取文件名(待查)
            print(待查.name, 结果)
