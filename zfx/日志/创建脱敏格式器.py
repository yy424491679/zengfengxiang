"""给输出端单独套一层敏感文字替换。"""

import copy
import json
import logging
import re
from collections.abc import Iterable


def 创建脱敏格式器(
    敏感值: str | Iterable[str], *, 基础格式器: logging.Formatter | None = None,
    替换为: str = "***", JSON模式: bool = False,
) -> logging.Formatter:
    """将这个输出端里的指定文字替换成掩码，包含格式化消息中出现的异常堆栈。

    功能说明:
        敏感值是一个字符串或一组非空字符串，区分大小写，重叠时优先匹配长值。
        默认用于文本。若基础格式器输出 JSON，请开启 JSON模式，按字符串值递归替换，
        对象的键名和数值保留原样。仅匹配提供的字面值，请勿将秘密放入键名。
        JSON 模式下，基础格式器必须输出有效 JSON，否则 format 会抛出 JSONDecodeError。其他输出端仍能使用原始记录。空列表可用于临时关闭替换。

    Args:
        敏感值 (str | Iterable[str]): 要按字面匹配并替换的字符串，或由多个字符串组成的可迭代对象。
        基础格式器 (logging.Formatter | None): 先负责排版的格式器；其输出再按敏感值处理。
        替换为 (str): 遇到敏感值时写入的替代文字。
        JSON模式 (bool): 基础格式器产生 JSON 时设为 True，按 JSON 字符串值处理并保留结构。

    Returns:
        logging.Formatter: 在该输出端替换指定字面值的格式器。

    Raises:
        TypeError: 敏感值不可遍历，或替代文字、基础格式器的类型不正确。
        ValueError: 敏感值列表中含空字符串或非字符串成员。
    """
    值列表 = [敏感值] if isinstance(敏感值, str) else list(敏感值)
    if any(not isinstance(值, str) or not 值 for 值 in 值列表):
        raise ValueError("每个敏感值必须是非空字符串")
    if not isinstance(替换为, str):
        raise TypeError("替换为必须是字符串")
    if 基础格式器 is not None and not isinstance(基础格式器, logging.Formatter):
        raise TypeError("基础格式器必须是 logging.Formatter")
    格式器 = logging.Formatter() if 基础格式器 is None else 基础格式器
    匹配词 = sorted(set(值列表), key=len, reverse=True)
    模式 = re.compile("|".join(re.escape(词) for 词 in 匹配词)) if 匹配词 else None

    def 替换(文本):
        return 模式.sub(lambda 匹配: 替换为, 文本) if 模式 else 文本

    def 替换各值(值):
        if isinstance(值, str):
            return 替换(值)
        if isinstance(值, dict):
            return {键: 替换各值(内容) for 键, 内容 in 值.items()}
        if isinstance(值, list):
            return [替换各值(内容) for 内容 in 值]
        return 值

    class 掩码格式器(logging.Formatter):
        def format(self, record: logging.LogRecord) -> str:
            文本 = 格式器.format(copy.copy(record))
            if not JSON模式:
                return 替换(文本)
            已脱敏 = json.dumps(替换各值(json.loads(文本)), ensure_ascii=False, separators=(",", ":"), allow_nan=False)
            return 已脱敏.encode("utf-8", "backslashreplace").decode("utf-8")

    return 掩码格式器()


if __name__ == "__main__":
    记录 = logging.makeLogRecord({"msg": "请求标签=%s，用户=%s", "args": ("样例A.1", "演示用户")})

    # 示例1：只遮盖一个已知值。
    print(创建脱敏格式器("样例A.1").format(记录))

    # 示例2：批量遮盖多段文字。
    print(创建脱敏格式器(["样例A.1", "演示用户"]).format(记录))

    # 示例3：空列表保留原文。
    print(创建脱敏格式器([]).format(记录))

    # 示例4：掩码本身可以包含反斜杠。
    print(创建脱敏格式器("演示用户", 替换为=r"访客\1").format(记录))

    # 示例5：空字符串无法作为匹配目标。
    try:
        创建脱敏格式器([""])
    except ValueError as 错误:
        print(错误)

    # 示例6：对 JSON 里的字符串值脱敏，保留数字和结构。
    业务数据 = {"用户": "演示用户", "数量": 3, "明细": ["订单属于演示用户"]}
    数据记录 = logging.makeLogRecord({"msg": json.dumps(业务数据, ensure_ascii=False)})
    格式器 = 创建脱敏格式器("演示用户", 基础格式器=logging.Formatter("%(message)s"), JSON模式=True)
    print(json.loads(格式器.format(数据记录)))
