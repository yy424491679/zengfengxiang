from datetime import datetime
from pathlib import Path


def 取目录创建时间(目录路径: str) -> str | None:
    """
    获取指定目录的创建时间。

    功能说明:
        读取目录属性中的时间。Windows 上通常为创建时间，Unix 上通常为元数据最后一次改变的时间。
        - 返回结果格式固定为 "YYYY-MM-DD HH:MM:SS"。
        - 在 Windows 上通常为目录创建时间；在部分系统上可能表现为元数据变更相关时间。
        - 当路径不存在、不是目录或读取失败时，返回 None。

    参数：
        目录路径 (str): 要读取的目录路径。

    返回值：
        str | None: 成功返回目录创建时间；失败返回 None。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return None

        时间戳 = 目录对象.stat().st_ctime
        return datetime.fromtimestamp(时间戳).strftime('%Y-%m-%d %H:%M:%S')
    except Exception:
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        print("示例1：查询空目录")
        print(取目录创建时间(根目录))

        print("示例2：加入一份订单")
        订单 = 根目录 / "订单.txt"
        订单.write_text("三笔订单", encoding="utf-8")
        print(取目录创建时间(根目录))

        print("示例3：加入下一级目录")
        月份 = 根目录 / "六月"
        月份.mkdir()
        (月份 / "报告.txt").touch()
        print(取目录创建时间(根目录))

        print("示例4：路径指向普通文件")
        print(取目录创建时间(订单))

        print("示例5：目录不存在")
        print(取目录创建时间(根目录 / "未创建"))

        print("示例6：应用场景：为工作区生成检查记录")
        for 工作区 in (根目录, 月份):
            结果 = 取目录创建时间(工作区)
            print(工作区.name, 结果)
