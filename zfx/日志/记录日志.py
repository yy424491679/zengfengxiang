import logging
from typing import Mapping


def 记录日志(
    记录器: logging.Logger | logging.LoggerAdapter,
    消息: object,
    *参数: object,
    级别: str | int = "信息",
    字段: Mapping[str, object] | None = None,
    附带调用栈: bool = False,
) -> None:
    """将一条消息写到指定记录器。

    功能说明:
        默认记录普通信息，可以改成调试、警告、错误或严重。
        消息中用 %s、%d 等占位，后面传入对应值。只有达到记录器和输出端级别才会写出。
        字段会作为 LogRecord 的附加属性，可用格式器显示。字段名与系统属性重名会抛出 KeyError。
        附带调用栈可查看程序如何走到当前位置。发生异常时可使用“记录异常”保留异常原因。

    Args:
        记录器 (logging.Logger | logging.LoggerAdapter): 接收本次操作的日志记录器。
        消息 (object): 日志正文，可以含 %s 等占位符。
        *参数 (object): 按顺序填入消息中 %s 等占位符的值。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        字段 (Mapping[str, object] | None): 随记录附加的业务字段，键是属性名，值可供格式器显示。
        附带调用栈 (bool): 是否在日志中记录程序到达调用处的调用栈。

    Returns:
        None: 将消息交给记录器，是否输出取决于级别与过滤器。

    Raises:
        TypeError: 级别既不是字符串也不是整数。
        ValueError: 级别名称未注册。
        KeyError: 写入时附加字段与 logging 保留字段重名。
    """
    if isinstance(级别, str):
        级别名 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL"}
        级别值 = logging.getLevelName(级别名.get(级别, 级别.upper()))
        if not isinstance(级别值, int):
            raise ValueError(f"无法识别的日志级别：{级别}")
    elif isinstance(级别, int) and not isinstance(级别, bool):
        级别值 = 级别
    else:
        raise TypeError("级别必须是字符串或整数")
    记录器.log(级别值, 消息, *参数, extra=字段, stack_info=附带调用栈, stacklevel=2)


if __name__ == "__main__":
    输出 = logging.Logger("任务", logging.INFO)
    输出.addHandler(logging.StreamHandler())

    # 示例1：记录普通消息
    记录日志(输出, "服务已启动")

    # 示例2：用参数填充数量
    记录日志(输出, "本轮处理 %d 个文件", 3)

    # 示例3：调试消息低于当前级别，会被忽略
    记录日志(输出, "仅排查问题时查看", 级别="调试")

    # 示例4：记录调用位置，方便定位谁触发了重试
    记录日志(输出, "正在重试", 级别=logging.WARNING, 附带调用栈=True)

    # 示例5：写错级别名会提示具体值
    try:
        记录日志(输出, "保存失败", 级别="重度")
    except ValueError as 错误:
        print(错误)

    # 示例6：让每个任务同时带上订单号及执行结果
    输出.handlers[0].setFormatter(logging.Formatter("%(levelname)s %(订单)s %(message)s"))
    for 订单, 数量 in [("A001", 8), ("A002", 0)]:
        记录日志(输出, "新增 %d 条", 数量, 字段={"订单": 订单}, 级别="警告" if 数量 == 0 else "信息")
