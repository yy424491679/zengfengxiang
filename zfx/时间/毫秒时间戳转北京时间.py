from datetime import datetime, timedelta, timezone
from typing import Literal, Union


def 毫秒时间戳转北京时间(毫秒时间戳: Union[int, str]) -> Union[str, Literal[False]]:
    """将 Unix 毫秒时间戳转换为固定 UTC+8 的北京时间，精确到秒。

    功能说明:
        将 Unix 毫秒时间戳转换为固定 UTC+8 的北京时间，精确到秒。

    Args:
        毫秒时间戳 (Union[int, str]): 整数毫秒数或其十进制字符串，支持负数和首尾空白。

    Returns:
        Union[str, Literal[False]]: 成功时返回 YYYY-MM-DD HH:MM:SS 格式的文本，省略当前秒内的毫秒部分。
            类型错误、无效文本或超出日期范围时返回 False。布尔值和浮点数均视为无效。

    Examples:
        >>> 毫秒时间戳转北京时间("1704067200123")
        '2024-01-01 08:00:00'
        >>> 毫秒时间戳转北京时间(-1)
        '1970-01-01 07:59:59'
    """
    if isinstance(毫秒时间戳, bool) or not isinstance(毫秒时间戳, (int, str)):
        return False
    try:
        北京时区 = timezone(timedelta(hours=8))
        起点 = datetime(1970, 1, 1, 8, tzinfo=北京时区)
        日期时间 = 起点 + timedelta(milliseconds=int(毫秒时间戳))
        return 日期时间.replace(tzinfo=None).isoformat(sep=" ", timespec="seconds")
    except (ValueError, OverflowError):
        return False


if __name__ == "__main__":
    print("示例1 · 接口中的毫秒时间戳")
    print(毫秒时间戳转北京时间(1704067200123))

    print("示例2 · 字符串形式的毫秒数")
    print(毫秒时间戳转北京时间("1704067200999"))

    print("示例3 · Unix 纪元起点")
    print(毫秒时间戳转北京时间(0))

    print("示例4 · 早于纪元一毫秒")
    print(毫秒时间戳转北京时间(-1))

    print("示例5 · 损坏的时间字段")
    print(毫秒时间戳转北京时间("不是时间戳"))

    print("示例6 · 应用场景：给多条订单添加北京时间")
    订单列表 = [{"号": "A", "创建毫秒": 1704067200123}, {"号": "B", "创建毫秒": "缺失"}]
    for 订单 in 订单列表:
        创建时间 = 毫秒时间戳转北京时间(订单["创建毫秒"])
        print(订单["号"], 创建时间 if 创建时间 is not False else "时间待核对")
