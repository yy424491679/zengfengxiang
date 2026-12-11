from contextlib import closing, contextmanager


@contextmanager
def 去重索引(使用磁盘索引):
    """为一次文本去重创建索引，交出一个判断函数。

    功能说明:
        第一次收到某段正文时返回 True。

    Args:
        使用磁盘索引 (bool): True 用临时 SQLite 文件记录已出现的值，False 用内存集合。

    Returns:
        AbstractContextManager[Callable[[str], bool]]: 上下文管理器。在 with 中取得判断函数，对首次出现的内容返回 True，再次出现返回 False。

    Notes:
        使用磁盘索引为 False 时使用内存集合，为 True 时使用 SQLite 私有临时数据库。
        索引只对本次 with 内的操作有效。关闭数据库后 SQLite 会自动清理临时数据库。
    """
    if not isinstance(使用磁盘索引, bool):
        raise TypeError("使用磁盘索引应为布尔值")
    if 使用磁盘索引:
        import sqlite3

        with closing(sqlite3.connect("")) as 数据库:
            数据库.execute("CREATE TABLE seen (line TEXT PRIMARY KEY) WITHOUT ROWID")

            def 记入数据库(正文):
                插入 = 数据库.execute("INSERT OR IGNORE INTO seen (line) VALUES (?)", (正文,))
                return 插入.rowcount == 1

            yield 记入数据库
    else:
        已出现 = set()

        def 记入集合(正文):
            if 正文 in 已出现:
                return False
            已出现.add(正文)
            return True

        yield 记入集合


if __name__ == "__main__":
    # 示例1：集合记录每一项第一次出现
    with 去重索引(False) as 首次出现:
        print(首次出现("订单"), 首次出现("订单"))

    # 示例2：用磁盘索引判断同样的两项
    with 去重索引(True) as 首次出现:
        print(首次出现("订单"), 首次出现("订单"))

    # 示例3：空白和空字符串分别计数
    with 去重索引(True) as 首次出现:
        print(首次出现(""), 首次出现(" "), 首次出现(""))

    # 示例4：每次开始处理一份新文件都会得到独立的索引
    with 去重索引(False) as 首次出现:
        print(首次出现("订单"))

    # 示例5：明确选择内存或磁盘模式
    try:
        with 去重索引("是") as 首次出现:
            pass
    except TypeError as 错误:
        print(错误)

    # 示例6：按原顺序选出第一次出现的发货编号
    with 去重索引(True) as 首次出现:
        发货编号 = (编号 for 编号 in ["A01", "B02", "A01", "C03"])
        for 编号 in 发货编号:
            if 首次出现(编号):
                print("发货", 编号)
