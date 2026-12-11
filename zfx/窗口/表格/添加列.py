from __future__ import annotations

from typing import Any


def 添加列(表格对象: Any, 列名: Any, *, 标题: Any = None, 宽度: int = 120) -> bool:
    """给表格添加新列。

    功能说明:
        这个函数用于在已有表格后面继续添加一列。
        适合运行过程中补充一列新数据。
        如果列名重复或参数不合法，会返回 False。

    Args:
        表格对象 (ttk.Treeview): 表格.添加() 返回的表格对象。
        列名 (Any): 新列的内部列名。
        标题 (Any): 表头显示文字，不传时默认和列名一致。
        宽度 (int): 新列宽度，默认 120。

    Returns:
        bool: 添加成功返回 True。失败时返回 False。
    """
    try:
        列名 = str(列名)
        if 列名 == "":
            return False
        宽度 = int(宽度)
        if 宽度 <= 0:
            return False

        现有列名 = list(getattr(表格对象, "_zfx_表格列名列表", list(表格对象["columns"])))
        if 列名 in 现有列名:
            return False

        现有列名.append(列名)
        表格对象.configure(columns=tuple(现有列名))
        表格对象.heading(列名, text=str(标题) if 标题 is not None else 列名)
        表格对象.column(列名, width=宽度, anchor="center")
        表格对象._zfx_表格列名列表 = 现有列名
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 父窗口 as 父窗口模块, 表格 as 表格模块

    print("===== 示例1：添加一列 =====")
    窗口 = 父窗口模块.创建("示例1", "420x260")
    表格 = 表格模块.添加(窗口, ["账号"])
    print("结果:", 表格模块.添加列(表格, "状态"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例2：添加后读取列名列表 =====")
    窗口 = 父窗口模块.创建("示例2", "420x260")
    表格 = 表格模块.添加(窗口, ["账号"])
    表格模块.添加列(表格, "积分")
    print("结果:", 表格模块.取列名列表(表格))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：指定表头标题 =====")
    窗口 = 父窗口模块.创建("示例3", "420x260")
    表格 = 表格模块.添加(窗口, ["账号"])
    print("结果:", 表格模块.添加列(表格, "score", 标题="积分"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：列名重复会返回 False =====")
    窗口 = 父窗口模块.创建("示例4", "420x260")
    表格 = 表格模块.添加(窗口, ["账号"])
    print("结果:", 表格模块.添加列(表格, "账号"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：表格对象无效 =====")
    print("结果:", 表格模块.添加列(None, "状态"))

    print("\n===== 示例6：应用场景-运行中补充积分列 =====")
    窗口 = 父窗口模块.创建("示例6", "420x260")
    表格 = 表格模块.添加(窗口, ["账号", "状态"])
    表格模块.添加列(表格, "积分")
    print("列名:", 表格模块.取列名列表(表格))
    if 窗口:
        窗口.destroy()

