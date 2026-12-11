import shutil
import os


def 复制(被复制文件名, 复制到文件名, 是否覆盖=False):
    """复制文件。

    功能说明:
        把源文件内容及可复制的元数据写到目标位置。目标已存在时由是否覆盖决定是否继续。

    Args:
        被复制文件名 (str | os.PathLike[str]): 源文件路径。
        复制到文件名 (str | os.PathLike[str]): 目标文件路径。
        是否覆盖 (bool): 目标已存在时是否覆盖，默认为 ``False``。

    Returns:
        bool: 复制成功时返回 ``True``，否则返回 ``False``。
    """
    try:
        if not 是否覆盖 and os.path.exists(复制到文件名):
            return False

        shutil.copy2(被复制文件名, 复制到文件名)
        return True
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
        print("示例1：把订单文件归档")
        print(复制(文件, 根目录 / "第一份.txt"))

        print("示例2：已有目标，默认保留")
        try:
            print(复制(空文件, 根目录 / "第一份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例3：指定可覆盖的目标")
        覆盖源 = 根目录 / "覆盖源.txt"
        覆盖源.write_text("修订版", encoding="utf-8")
        try:
            print(复制(覆盖源, 根目录 / "第一份.txt", True))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例4：源文件不存在")
        try:
            print(复制(缺失, 根目录 / "第二份.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例5：目标的父目录不存在")
        try:
            print(复制(根目录 / "第一份.txt", 根目录 / "未建目录" / "结果.txt"))
        except OSError as 错误:
            print("无法执行：", 错误)

        print("示例6：应用场景：归档当天生成的两份报告")
        归档 = 根目录 / "日报"
        归档.mkdir()
        for 名称 in ("早班.txt", "晚班.txt"):
            来源 = 根目录 / 名称
            来源.write_text("交接记录", encoding="utf-8")
            复制(来源, 归档 / 名称)
        print([项.name for 项 in sorted(归档.iterdir())])
