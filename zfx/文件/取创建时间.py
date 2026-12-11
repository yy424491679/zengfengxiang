import os


def 取创建时间(文件完整路径):
    """返回文件属性中的时间戳。

    功能说明:
        Windows 上表示创建时间，Unix 上通常表示元数据最后一次改变的时间。

    Args:
        文件完整路径 (str | os.PathLike[str]): 文件完整路径。

    Returns:
        float | None: 成功时返回 ``float`` 时间戳；失败时返回 ``None``。
    """
    try:
        return os.path.getctime(文件完整路径)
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
        print(取创建时间(文件))

        print("示例2：传入普通路径字符串")
        print(取创建时间(str(文件)))

        print("示例3：检查空文件")
        print(取创建时间(空文件))

        print("示例4：检查尚未生成的文件")
        print(取创建时间(缺失))

        print("示例5：查看有多层扩展名的归档路径")
        print(取创建时间(根目录 / "数据.tar.gz"))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 取创建时间(待查)
            print(待查.name, 结果)
