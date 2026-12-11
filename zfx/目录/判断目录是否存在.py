from pathlib import Path


def 判断目录是否存在(目录路径: str) -> bool:
    """
    判断指定路径是否存在且为目录。

    功能说明:
        - 仅当路径存在并且类型为目录时返回 True。
        - 路径不存在、路径为文件或发生异常时返回 False。

    参数：
        目录路径 (str): 要判断的目录路径。

    返回值：
        bool: 路径存在且为目录返回 True；否则返回 False。
    """
    try:
        return Path(目录路径).is_dir()
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(判断目录是否存在(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(判断目录是否存在(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(判断目录是否存在(根目录))

        print("示例4：路径指向普通文件")
        print(判断目录是否存在(订单))

        print("示例5：目录不存在")
        print(判断目录是否存在(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 判断目录是否存在(工作区)
            print(工作区.name, 结果)
