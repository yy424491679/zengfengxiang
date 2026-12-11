import os


def 取文件所在目录(文件完整路径):
    """返回文件所在目录路径。

    功能说明:
        从路径中分离出所在目录；只给文件名时目录部分是空字符串。

    Args:
        文件完整路径 (str | os.PathLike[str]): 文件完整路径。

    Returns:
        str | None: 成功时返回目录路径字符串；失败时返回 ``None``。
    """
    try:
        return os.path.dirname(os.path.abspath(文件完整路径))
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
        print(取文件所在目录(文件))

        print("示例2：传入普通路径字符串")
        print(取文件所在目录(str(文件)))

        print("示例3：检查空文件")
        print(取文件所在目录(空文件))

        print("示例4：检查尚未生成的文件")
        print(取文件所在目录(缺失))

        print("示例5：无效的路径类型")
        print(取文件所在目录(None))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 取文件所在目录(待查)
            print(待查.name, 结果)
