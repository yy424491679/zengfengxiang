import logging
import sys
from typing import Mapping


def 记录异常(
    记录器: logging.Logger | logging.LoggerAdapter,
    消息: str = "操作失败",
    *参数: object,
    异常: BaseException | None = None,
    字段: Mapping[str, object] | None = None,
) -> None:
    """以错误级别写入消息、异常类型和堆栈，方便在日志中定位出错的代码行。

    功能说明:
        放在 except 内可以自动取得当前异常。在 except 外请通过“异常”传入先前保存的异常对象。
        未提供异常且当前没有异常时抛出 RuntimeError。消息支持 %s 等占位符，字段可交给格式器显示。

    Args:
        记录器 (logging.Logger | logging.LoggerAdapter): 接收本次操作的日志记录器。
        消息 (str): 日志正文，可以含 %s 等占位符。
        *参数 (object): 按顺序填入消息中 %s 等占位符的值。
        异常 (BaseException | None): 需要记录的异常对象；省略时从当前 except 块取得。
        字段 (Mapping[str, object] | None): 随记录附加的业务字段，键是属性名，值可供格式器显示。

    Returns:
        None: 将异常交给指定记录器后返回。

    Raises:
        RuntimeError: 当前没有正在处理的异常，也未显式提供异常对象。
        TypeError: 显式提供的异常不是 BaseException 实例。
        KeyError: 写入时附加字段与 logging 保留字段重名。
    """
    if 异常 is None:
        异常 = sys.exc_info()[1]
        if 异常 is None:
            raise RuntimeError("请在 except 中调用，或通过“异常”传入异常对象")
    elif not isinstance(异常, BaseException):
        raise TypeError("异常必须是异常对象")
    记录器.error(消息, *参数, exc_info=(type(异常), 异常, 异常.__traceback__), extra=字段, stacklevel=2)


if __name__ == "__main__":
    输出 = logging.Logger("入库")
    输出.addHandler(logging.StreamHandler())

    # 示例1：在异常处理处记录默认消息
    try:
        int("三")
    except ValueError:
        记录异常(输出)

    # 示例2：把出错的输入放在消息里
    try:
        int("空")
    except ValueError:
        记录异常(输出, "数量无效，输入为 %r", "空")

    # 示例3：稍后统一记录先前捕获的异常
    try:
        {}["名称"]
    except KeyError as 错误:
        暂存 = 错误
    记录异常(输出, "缺少栏目", 异常=暂存)

    # 示例4：新建的异常也可以记录，此时没有抛出位置
    记录异常(输出, "参数不完整", 异常=ValueError("必须填写文件名"))

    # 示例5：忘记提供异常时获得明确反馈
    try:
        记录异常(输出)
    except RuntimeError as 错误:
        print(错误)

    # 示例6：批量导入时保留有问题的行号，并继续下一行
    for 行号, 原值 in enumerate(["42", "未填", "15"], 1):
        try:
            int(原值)
        except ValueError:
            记录异常(输出, "第 %d 行数量填写错误", 行号, 字段={"行号": 行号})
