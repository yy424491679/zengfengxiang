from pathlib import Path


def 取目录下所有文件(目录路径: str, 是否递归: bool = False) -> list[str] | None:
    """获取指定目录下的全部文件路径列表。

    功能说明:
        - 当“是否递归”为 False 时，仅返回第一层文件。
        - 当“是否递归”为 True 时，递归返回所有层级的文件。
        - 返回结果为字符串列表，内容为文件绝对路径。
        - 路径不存在、不是目录或读取失败时返回 None。

    Args:
        目录路径 (str): 要读取的目录。相对路径以当前工作目录为起点，空字符串也指向工作目录。
        是否递归 (bool): 是否递归读取全部文件，默认为 False。

    Returns:
        list[str] | None: 成功返回文件的绝对路径列表，顺序由文件系统决定。有效目录下无符合条件的文件时返回 []；失败返回 None。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return None

        if 是否递归:
            return [str(子项.resolve()) for 子项 in 目录对象.rglob('*') if 子项.is_file()]
        return [str(子项.resolve()) for 子项 in 目录对象.iterdir() if 子项.is_file()]
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(取目录下所有文件(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(取目录下所有文件(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(取目录下所有文件(根目录, True))

        print("示例4：路径指向普通文件")
        print(取目录下所有文件(订单))

        print("示例5：目录不存在")
        print(取目录下所有文件(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 取目录下所有文件(工作区)
            print(工作区.name, 结果)
