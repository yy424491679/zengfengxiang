if not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.mysqlx"

from .._mysql写入 import _写入会话


def 引用标识符(名称: str) -> str:
    """将一个表名或列名变成可安全拼入 MySQL 语句的带反引号名称。

    功能说明:
        将一个表名或列名变成可安全拼入 MySQL 语句的带反引号名称。

    Args:
        名称 (str): 需要安全引用的数据库标识符，例如表名或列名。

    Returns:
        str: 带反引号的名称字符串。字段值请用 %s 占位符和参数序列传递。

    Notes:
        1 至 64 个字母、汉字、数字或下划线。点号、空格和 SQL 表达式会被拒绝。
    """
    return _写入会话.安全名称(名称)


if __name__ == "__main__":


    # 示例1：普通表名
    print(引用标识符('books'))

    # 示例2：中文字段
    print(引用标识符('书名'))

    # 示例3：与 SQL 关键字同名
    print(引用标识符('order'))

    # 示例4：拒绝带点的复合名称
    try:
        引用标识符('library.books')
    except ValueError as 错误:
        print(错误)

    # 示例5：空名字
    try:
        引用标识符('')
    except ValueError as 错误:
        print(错误)

    # 示例6：把用户选中的栏位拼成报表标题
    栏位 = ['id', '书名', '库存']
    列清单 = ', '.join(引用标识符(字段) for 字段 in 栏位)
    print('SELECT ' + 列清单 + ' FROM ' + 引用标识符('books'))
