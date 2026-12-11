from pathlib import Path


def 取目录下文件数量(目录路径: str) -> int:
    """
    获取指定目录下的直接文件数量。

    功能说明:
        - 仅统计当前目录第一层的文件，不递归统计子目录中的文件。
        - 隐藏文件若实际存在，也会被计入结果。
        - 当路径不存在、不是目录或读取失败时，返回 -1。

    参数：
        目录路径 (str): 要统计的目录路径。

    返回值：
        int: 成功返回文件数量；失败返回 -1。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return -1

        return sum(1 for 子项 in 目录对象.iterdir() if 子项.is_file())
    except Exception:
        return -1


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(取目录下文件数量(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(取目录下文件数量(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(取目录下文件数量(根目录))

        print("示例4：路径指向普通文件")
        print(取目录下文件数量(订单))

        print("示例5：目录不存在")
        print(取目录下文件数量(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 取目录下文件数量(工作区)
            print(工作区.name, 结果)
