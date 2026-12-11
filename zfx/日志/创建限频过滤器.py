import logging
import math
import time
from collections import OrderedDict
from threading import Lock


def 创建限频过滤器(间隔秒数: float, *, 分组字段: str | None = None, 最多分组: int = 1024) -> logging.Filter:
    """让同一类消息在给定间隔内最多输出一次，适合持续重试时避免日志刷屏。

    功能说明:
        每个记录器名和级别独立计数，默认再按未填参数的消息模板分组。提供分组字段时，以其文字值替代模板；
        缺少字段的记录仍按模板分组。间隔为 0 表示全部放行。时间从上次放行开始计算。
        一个实例可供多个线程共用。超过分组上限会淘汰最早放行的分组；它再次出现时会立即放行。
        请把实例加在记录器上，或为每个输出端各建一个实例，避免多个输出端争用同一份计数。

    Args:
        间隔秒数 (float): 同一组消息两次放行之间的最短秒数；0 放行全部。
        分组字段 (str | None): 可选的自定义记录字段名，用它的值区分不同任务或来源。
        最多分组 (int): 内存中同时保存的限频分组上限。

    Returns:
        logging.Filter: 按分组控制相同消息输出频率的过滤器。

    Raises:
        TypeError: 间隔秒数不是数值。
        ValueError: 间隔不是非负有限数，分组上限不是正整数，或分组字段名无效。
    """
    if isinstance(间隔秒数, bool) or not isinstance(间隔秒数, (float, int)):
        raise TypeError("间隔秒数必须是数值")
    if not math.isfinite(间隔秒数) or 间隔秒数 < 0:
        raise ValueError("间隔秒数必须是有限的非负数")
    if isinstance(最多分组, bool) or not isinstance(最多分组, int) or 最多分组 < 1:
        raise ValueError("最多分组必须是正整数")
    if 分组字段 is not None and (not isinstance(分组字段, str) or not 分组字段):
        raise ValueError("分组字段必须是非空字符串或 None")

    class 限频过滤器(logging.Filter):
        def __init__(self) -> None:
            super().__init__()
            self.已放行: OrderedDict[tuple[str, int, bool, str], float] = OrderedDict()
            self.锁 = Lock()

        def filter(self, record: logging.LogRecord) -> bool:
            if 间隔秒数 == 0:
                return True
            if 分组字段 is not None and 分组字段 in record.__dict__:
                按字段, 分组值 = True, record.__dict__[分组字段]
            else:
                按字段, 分组值 = False, record.msg
            键 = (record.name, record.levelno, 按字段, str(分组值))
            with self.锁:
                此刻 = time.monotonic()
                上次 = self.已放行.get(键)
                if 上次 is not None and 此刻 - 上次 < 间隔秒数:
                    return False
                self.已放行[键] = 此刻
                self.已放行.move_to_end(键)
                if len(self.已放行) > 最多分组:
                    self.已放行.popitem(last=False)
                return True

    return 限频过滤器()


if __name__ == "__main__":
    记录 = logging.makeLogRecord({"name": "下载", "msg": "暂时不可用"})

    # 示例1：同一条消息第一次通过，随后被拦下
    过滤 = 创建限频过滤器(5)
    print(过滤.filter(记录), 过滤.filter(记录))

    # 示例2：间隔设为零，临时关闭限频
    全部 = 创建限频过滤器(0)
    print(全部.filter(记录), 全部.filter(记录))

    # 示例3：给最多一个分组保留计时状态
    单组 = 创建限频过滤器(10, 最多分组=1)
    print(单组.filter(记录))

    # 示例4：按接口名分别计时
    按接口 = 创建限频过滤器(30, 分组字段="接口")
    for 接口 in ["目录", "详情", "目录"]:
        print(接口, 按接口.filter(logging.makeLogRecord({"接口": 接口, "msg": "重试"})))

    # 示例5：负间隔会被拒绝
    try:
        创建限频过滤器(-1)
    except ValueError as 错误:
        print(错误)

    # 示例6：三次重试只报告一次；不同级别的最终错误仍会写出
    下载 = logging.Logger("下载")
    下载.addHandler(logging.StreamHandler())
    下载.addFilter(创建限频过滤器(60))
    for 次数 in range(1, 4):
        下载.warning("下载超时，第 %d 次", 次数)
    下载.error("下载失败，请稍后再试")
