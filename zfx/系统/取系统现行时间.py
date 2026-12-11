import datetime


def 取系统现行时间():
    """获取当前系统时间文本。

    功能说明:
        - 这个函数用于读取当前电脑的系统时间，并格式化成容易直接使用的字符串。
        - 返回格式固定为 ``年-月-日 时:分:秒``，适合写日志、显示时间、记录操作时刻。
        - 如果读取失败，函数会返回空字符串，而不是抛出异常。

    Returns:
        str: 成功时返回格式化后的时间字符串；失败时返回空字符串 ``""``。
    """
    try:
        当前时间 = datetime.datetime.now()
        return 当前时间.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return ""


if __name__ == "__main__":
    from datetime import datetime as 日期时间
    from unittest.mock import patch

    with patch.object(datetime, "datetime") as 时钟:
        print("示例1：显示样本时间")
        时钟.now.return_value = 日期时间(2025, 6, 1, 8, 30)
        print(取系统现行时间())

        print("示例2：午夜")
        时钟.now.return_value = 日期时间(2025, 6, 2)
        print(取系统现行时间())

        print("示例3：跨年之前")
        时钟.now.return_value = 日期时间(2025, 12, 31, 23, 59, 59)
        print(取系统现行时间())

        print("示例4：闰日")
        时钟.now.return_value = 日期时间(2024, 2, 29)
        print(取系统现行时间())

        print("示例5：读取失败")
        时钟.now.side_effect = OSError("模拟失败")
        print(取系统现行时间())

        print("示例6：应用场景：给交接记录加上时间")
        时钟.now.side_effect = None
        时钟.now.return_value = 日期时间(2025, 6, 1, 17, 30)
        print(f"[{取系统现行时间()}] 晚班接班")
