import datetime


def 取时区():
    """获取当前系统的时区名称。

    功能说明:
        - 这个函数用于读取当前系统时间所对应的时区信息。
        - 它适合在日志记录、跨时区程序、接口调试和环境检查时使用。
        - 如果系统没有成功返回时区名称，函数会返回 ``None``，而不是直接报错。

    Returns:
        str | None: 成功时返回时区字符串；失败时返回 ``None``。
    """
    try:
        当前时间 = datetime.datetime.now().astimezone()
        时区信息 = 当前时间.tzinfo
        return str(时区信息) if 时区信息 is not None else None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import patch

    with patch.object(datetime, "datetime") as 时钟:
        print("示例1：协调世界时")
        本地 = 时钟.now.return_value.astimezone.return_value
        本地.tzinfo = datetime.timezone.utc
        print(取时区())

        print("示例2：东八区")
        本地.tzinfo = datetime.timezone(datetime.timedelta(hours=8))
        print(取时区())

        print("示例3：带半小时偏移的时区")
        本地.tzinfo = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
        print(取时区())

        print("示例4：没有时区信息")
        本地.tzinfo = None
        print(取时区())

        print("示例5：时钟不可用")
        时钟.now.side_effect = OSError("模拟失败")
        print(取时区())

        print("示例6：应用场景：在跨时区日报中标示记录来源")
        时钟.now.side_effect = None
        本地.tzinfo = datetime.timezone.utc
        print({"报告": "值班日报", "时间基准": 取时区() or "未知"})
