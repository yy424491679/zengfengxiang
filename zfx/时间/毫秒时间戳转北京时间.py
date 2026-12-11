from datetime import datetime, timedelta, timezone
from typing import Literal, Union


def 毫秒时间戳转北京时间(毫秒时间戳: Union[int, str]) -> Union[str, Literal[False]]:
    """将 Unix 毫秒时间戳转换为固定 UTC+8 的北京时间，精确到秒。

    参数
        毫秒时间戳：整数毫秒数或其十进制字符串，支持负数和首尾空白。

    返回值
        成功时返回 YYYY-MM-DD HH:MM:SS 格式的文本，省略当前秒内的毫秒部分。
        类型错误、无效文本或超出日期范围时返回 False。布尔值和浮点数均视为无效。

    示例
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
