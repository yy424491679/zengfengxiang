from pathlib import Path


def 取目录大小(目录路径: str) -> int:
    """计算指定目录的总大小，单位为字节。

    功能说明:
        - 会递归统计目录下所有文件的大小总和。
        - 默认忽略遍历过程中无法访问或已失效的单个文件。
        - 当路径不存在、不是目录或整体计算失败时，返回 0。

    Args:
        目录路径 (str): 要计算大小的目录路径。

    Returns:
        int: 目录总大小（字节）；失败返回 0。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return 0

        总大小 = 0
        for 子项 in 目录对象.rglob('*'):
            if 子项.is_file():
                try:
                    总大小 += 子项.stat().st_size
                except Exception:
                    continue

        return 总大小
    except Exception:
        return 0


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(取目录大小(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(取目录大小(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(取目录大小(根目录))

        print("示例4：路径指向普通文件")
        print(取目录大小(订单))

        print("示例5：目录不存在")
        print(取目录大小(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 取目录大小(工作区)
            print(工作区.name, 结果)
