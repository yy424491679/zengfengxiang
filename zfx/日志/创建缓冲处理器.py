import logging
from logging.handlers import MemoryHandler


def 创建缓冲处理器(
    目标: logging.Handler, 容量: int = 100, *, 触发级别: str | int = "错误",
) -> MemoryHandler:
    """先在内存保存日志，达到指定条数、遇到较高级别的记录、手动 flush 或正常 close 时，按原顺序交给目标。

    功能说明:
        容量单位是记录条数。目标自己的级别和过滤器仍生效。创建后请把缓冲处理器挂到记录器上，
        目标只供它转发，否则同一条可能写两次。关闭缓冲后由调用方关闭目标。
        进程突然中止时尚在内存中的日志会丢失，适合批量输出及围绕错误查看前面的操作。

    Args:
        目标 (logging.Handler): 缓冲刷新时接收日志的输出端。
        容量 (int): 在内存中最多积攒多少条记录就触发写出，至少为 1。
        触发级别 (str | int): 遇到该级别及以上的消息时立即写出当前积攒的记录。

    Returns:
        logging.handlers.MemoryHandler: 可挂载、手动刷新和关闭的缓冲处理器。

    Raises:
        TypeError: 目标不是日志处理器，或触发级别的类型不正确。
        ValueError: 容量不是正整数，或触发级别名称未注册。
    """
    if not isinstance(目标, logging.Handler):
        raise TypeError("目标必须是 logging.Handler")
    if type(容量) is not int or 容量 < 1:
        raise ValueError("容量必须是正整数")
    if isinstance(触发级别, str):
        名称 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL"}
        级别 = logging.getLevelName(名称.get(触发级别, 触发级别.upper()))
        if not isinstance(级别, int):
            raise ValueError(f"无法识别的触发级别：{触发级别}")
    elif type(触发级别) is int:
        级别 = 触发级别
    else:
        raise TypeError("触发级别必须是字符串或整数")

    class 分批处理器(MemoryHandler):
        def flush(self) -> None:
            self.acquire()
            try:
                if self.target is None:
                    return
                已处理 = 0
                try:
                    for 记录 in self.buffer:
                        if 记录.levelno >= self.target.level:
                            self.target.handle(记录)
                        已处理 += 1
                finally:
                    # 自定义目标抛错时，已成功转交的记录不再重复发送。
                    del self.buffer[:已处理]
            finally:
                self.release()

    return 分批处理器(容量, flushLevel=级别, target=目标)


if __name__ == "__main__":
    import io

    文本 = io.StringIO()
    目标 = logging.StreamHandler(文本)
    测试记录 = logging.makeLogRecord({"msg": "开始读取", "levelno": logging.INFO})

    # 示例1：未达到容量时暂存在内存
    缓冲 = 创建缓冲处理器(目标, 2)
    缓冲.handle(测试记录)
    print("已写入", repr(文本.getvalue()))
    缓冲.close()

    # 示例2：容量为一时每条都会转发
    即时 = 创建缓冲处理器(目标, 1)
    即时.handle(测试记录)
    即时.close()

    # 示例3：手动刷新不必等到缓冲满
    手动 = 创建缓冲处理器(目标)
    手动.handle(测试记录)
    手动.flush()
    手动.close()

    # 示例4：容量不能为零
    try:
        创建缓冲处理器(目标, 0)
    except ValueError as 错误:
        print(错误)

    # 示例5：触发级别写错会报错
    try:
        创建缓冲处理器(目标, 触发级别="着急")
    except ValueError as 错误:
        print(错误)

    # 示例6：上传失败时立即写出失败前的步骤，便于定位卡在哪一步
    批次 = logging.Logger("上传")
    过程 = 创建缓冲处理器(目标, 50, 触发级别="警告")
    批次.addHandler(过程)
    批次.info("第一步：打开文件")
    批次.info("第二步：连接服务")
    批次.warning("连接超时")
    print(文本.getvalue())
    批次.removeHandler(过程)
    过程.close()
