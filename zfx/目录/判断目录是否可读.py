import os
from pathlib import Path


def 判断目录是否可读(目录路径: str) -> bool:
    """判断指定目录是否具有读取权限。

    功能说明:
        - 仅当路径存在且为目录时才进行判断。
        - 内部使用系统权限检测方式判断当前进程是否可读。
        - 路径不存在、不是目录或判断失败时返回 False。

    Args:
        目录路径 (str): 要判断的目录路径。

    Returns:
        bool: 当前目录可读返回 True；否则返回 False。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return False

        return os.access(目录对象, os.R_OK)
    except Exception:
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(判断目录是否可读(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(判断目录是否可读(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(判断目录是否可读(根目录))

        print("示例4：路径指向普通文件")
        print(判断目录是否可读(订单))

        print("示例5：目录不存在")
        print(判断目录是否可读(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 判断目录是否可读(工作区)
            print(工作区.name, 结果)
