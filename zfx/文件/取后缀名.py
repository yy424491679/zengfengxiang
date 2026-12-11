import os


def 取后缀名(文件完整路径, 是否包含点号=True):
    """返回文件后缀名。

    功能说明:
        提取路径最后一段的扩展名，可选择是否包含开头的点号。

    Args:
        文件完整路径 (str | os.PathLike[str]): 文件完整路径。
        是否包含点号 (bool): 返回结果是否保留 ``.``，默认为 ``True``。

    Returns:
        str | None: 成功时返回后缀名字符串；失败时返回 ``None``。
    """
    try:
        后缀名 = os.path.splitext(文件完整路径)[1]
        if 是否包含点号:
            return 后缀名
        return 后缀名.lstrip(".")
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
        print(取后缀名(文件))

        print("示例2：传入普通路径字符串")
        print(取后缀名(str(文件)))

        print("示例3：省略后缀或点号")
        print(取后缀名(文件, False))

        print("示例4：处理没有后缀的文件名")
        print(取后缀名(根目录 / "README"))

        print("示例5：无效的路径类型")
        print(取后缀名(None))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 取后缀名(待查)
            print(待查.name, 结果)
