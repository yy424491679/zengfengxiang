import os


def 枚举(目录路径):
    """递归枚举目录中的所有文件。

    功能说明:
        递归遍历指定目录及其子目录，收集文件路径，不把目录本身加入列表。

    Args:
        目录路径 (str | os.PathLike[str]): 要枚举的目录路径。

    Returns:
        list[str] | Literal[False]: 成功时返回文件完整路径列表；失败时返回 ``False``。
    """
    文件列表 = []
    try:
        for 根目录, _, 文件名 in os.walk(目录路径):
            for 文件 in 文件名:
                文件完整路径 = os.path.join(根目录, 文件)
                文件列表.append(文件完整路径)
        return 文件列表
    except Exception:
        return False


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
        print("示例1：列出临时目录的文件")
        print(枚举(根目录))

        print("示例2：接受普通路径字符串")
        print(枚举(str(根目录)))

        print("示例3：空目录")
        空目录 = 根目录 / "空目录"
        空目录.mkdir()
        print(枚举(空目录))

        print("示例4：缺失目录")
        print(枚举(缺失))

        print("示例5：包含子文件夹")
        (空目录 / "收款.csv").touch()
        print(枚举(根目录))

        print("示例6：应用场景：为对账任务找出全部 CSV")
        全部 = 枚举(根目录)
        print([Path(路径).name for 路径 in 全部 if 路径.endswith(".csv")])
