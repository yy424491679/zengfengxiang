"""给一组相关日志附上相同的业务字段。"""

import logging
from collections.abc import Mapping
from typing import Any


class _字段适配器(logging.LoggerAdapter):
    def process(self, msg, kwargs):
        单次字段 = kwargs.get("extra")
        kwargs["extra"] = self.extra if 单次字段 is None else {**self.extra, **单次字段}
        return msg, kwargs


def 绑定日志字段(记录器: logging.Logger | logging.LoggerAdapter, 字段: Mapping[str, Any] | None = None,
             **附加字段: Any) -> logging.LoggerAdapter:
    """为接下来的日志附加任务号、来源等固定字段，返回可调用 info、warning 等方法的日志适配器。

    功能说明:
        可用字典或中文关键字传字段。合并顺序是已有字段、字典、关键字、单次调用的 extra，后者优先。
        字段值会进入 LogRecord；想在输出中看见它，请在格式器中用 %(任务号)s 等占位符，或用 JSON 输出。
        每次绑定会复制字段映射；请勿使用 message、name、asctime 等 logging 自带的字段名。
        标准 LoggerAdapter 和此函数创建的适配器均支持继续绑定；自定义适配器仍按自己的 process 规则处理。

    Args:
        记录器 (logging.Logger | logging.LoggerAdapter): 接收本次操作的日志记录器。
        字段 (Mapping[str, Any] | None): 随记录附加的业务字段，键是属性名，值可供格式器显示。
        **附加字段 (Any): 按关键字给出的固定字段，例如 任务号="A01"。

    Returns:
        logging.LoggerAdapter: 写日志时会自动带上这些业务字段的适配器。

    Raises:
        TypeError: 记录器类型不正确，或字段不是映射。
        ValueError: 字段名为空、不是字符串，或与 logging 已有的记录字段重名。
    """
    if not isinstance(记录器, (logging.Logger, logging.LoggerAdapter)):
        raise TypeError("记录器需要是 logging.Logger 或 logging.LoggerAdapter")
    if 字段 is not None and not isinstance(字段, Mapping):
        raise TypeError("字段需要是一个映射")
    # 保留用户自定义适配器的转换行为；标准适配器旧版本会直接覆盖每次的 extra。
    层次 = []
    while type(记录器) is logging.LoggerAdapter or isinstance(记录器, _字段适配器):
        层次.append(记录器.extra or {})
        记录器 = 记录器.logger
    合并 = {}
    for 先前字段 in reversed(层次):
        合并.update(先前字段)
    if 字段 is not None:
        合并.update(字段)
    合并.update(附加字段)
    保留名 = set(logging.makeLogRecord({}).__dict__) | {"message", "asctime"}
    for 名称 in 合并:
        if not isinstance(名称, str) or not 名称:
            raise ValueError("字段名称必须是非空字符串")
        if 名称 in 保留名:
            raise ValueError(f"字段 {名称!r} 已被 logging 使用")
    return _字段适配器(记录器, 合并)


if __name__ == "__main__":
    import sys

    记录器 = logging.Logger("导入", logging.INFO)
    输出 = logging.StreamHandler(sys.stdout)
    输出.setFormatter(logging.Formatter("%(任务)s %(阶段)s %(message)s", defaults={"任务": "-", "阶段": "-"}))
    记录器.addHandler(输出)

    # 示例1：多个消息携带同一任务名
    任务日志 = 绑定日志字段(记录器, 任务="收件")
    任务日志.info("开始")
    任务日志.info("完成")

    # 示例2：用字典传入字段
    绑定日志字段(记录器, {"阶段": "准备"}).info("检查目录")

    # 示例3：可以绑定空字段
    绑定日志字段(记录器).warning("队列等待中")

    # 示例4：标准保留名会被提前发现
    try:
        绑定日志字段(记录器, name="冲突")
    except ValueError as 错误:
        print(错误)

    # 示例5：当次调用临时覆盖绑定值
    绑定日志字段(记录器, 阶段="平时").info("手动刷新", extra={"阶段": "临时"})

    # 示例6：总任务共享名称，逐阶段补充字段
    批次 = 绑定日志字段(记录器, 任务="每日归档")
    for 阶段 in ("读取", "筛选", "写入"):
        绑定日志字段(批次, 阶段=阶段).info("执行成功")
