import os


def 取大小KB(文件完整路径):
    """返回文件大小，单位为 KB。

    功能说明:
        先读取字节数，再除以 1024，因此允许小于 1 KB 的小数。

    Args:
        文件完整路径 (str | os.PathLike[str]): 要获取大小的文件完整路径。

    Returns:
        float | None: 文件大小的 KB 值；获取失败时返回 ``None``。
    """
    try:
        大小B = os.path.getsize(文件完整路径)
        return 大小B / 1024.0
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
        print(取大小KB(文件))

        print("示例2：传入普通路径字符串")
        print(取大小KB(str(文件)))

        print("示例3：检查空文件")
        print(取大小KB(空文件))

        print("示例4：检查尚未生成的文件")
        print(取大小KB(缺失))

        print("示例5：查看有多层扩展名的归档路径")
        print(取大小KB(根目录 / "数据.tar.gz"))

        print("示例6：应用场景：为导出清单中的文件生成核对表")
        for 待查 in (文件, 空文件, 缺失):
            结果 = 取大小KB(待查)
            print(待查.name, 结果)
