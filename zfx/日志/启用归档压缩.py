import gzip
import logging
import os
import shutil
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler
from pathlib import Path
from tempfile import NamedTemporaryFile


def 启用归档压缩(处理器: logging.Handler, *, 压缩级别: int = 6) -> None:
    """给轮转处理器开启 gzip 压缩，使后续归档自动以 .gz 结尾。

    功能说明:
        当前日志保持可直接阅读。
        请在首次写入前设置。已有的未压缩历史不会自动迁移，切换格式后需单独管理旧历史。
        压缩级别为 1 到 9，数值越大通常占用的 CPU 越多。压缩在写入线程中进行。
        先向同目录临时文件流式压缩，完成后再替换归档并移除源文件。保留份数沿用处理器设置。

    Args:
        处理器 (logging.Handler): 由大小或时间轮转产生归档文件的文件处理器。
        压缩级别 (int): gzip 压缩强度，1 到 9；较高值通常更耗 CPU。

    Returns:
        None: 在传入的处理器上配置后续归档的 gzip 压缩方式。

    Raises:
        TypeError: 处理器不支持按大小或按时间轮转。
        ValueError: 压缩级别不是 1 到 9 的整数，或处理器已有其他自定义归档规则。
    """
    if not isinstance(处理器, (RotatingFileHandler, TimedRotatingFileHandler)):
        raise TypeError("需要按大小或时间轮转的文件处理器")
    if type(压缩级别) is not int or not 1 <= 压缩级别 <= 9:
        raise ValueError("压缩级别必须是 1 到 9 的整数")

    def 归档名称(原名: str) -> str:
        return 原名 + ".gz"

    def 压缩归档(来源: str, 目标: str) -> None:
        if not os.path.exists(来源):  # 延迟创建的日志可能尚未写入
            return
        临时路径 = None
        try:
            with open(来源, "rb") as 输入, NamedTemporaryFile(dir=Path(目标).parent, delete=False) as 临时:
                临时路径 = Path(临时.name)
                with gzip.GzipFile(filename="", fileobj=临时, mode="wb", compresslevel=压缩级别) as 输出:
                    shutil.copyfileobj(输入, 输出)
            os.replace(临时路径, 目标)
            os.remove(来源)
        finally:
            if 临时路径 is not None:
                临时路径.unlink(missing_ok=True)

    处理器.acquire()
    try:
        当前规则 = (处理器.namer, 处理器.rotator)
        if 当前规则 != (None, None) and 当前规则 != getattr(处理器, "_zfx_压缩规则", None):
            raise ValueError("该处理器已有自定义归档规则")
        处理器.namer = 归档名称
        处理器.rotator = 压缩归档
        setattr(处理器, "_zfx_压缩规则", (归档名称, 压缩归档))
    finally:
        处理器.release()


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        文件 = RotatingFileHandler(目录 / "服务.log", maxBytes=256, backupCount=2, encoding="utf-8")
        try:
            # 示例1：启用默认压缩
            启用归档压缩(文件)
            print(文件.rotation_filename("服务.log.1"))

            # 示例2：降低压缩级别，适合写入较忙的服务
            启用归档压缩(文件, 压缩级别=1)

            # 示例3：提高压缩级别，为长时间留存节省空间
            启用归档压缩(文件, 压缩级别=9)

            # 示例4：越界的压缩级别会被拒绝
            try:
                启用归档压缩(文件, 压缩级别=10)
            except ValueError as 错误:
                print(错误)

            # 示例5：按天轮转也可以压缩
            每日 = TimedRotatingFileHandler(目录 / "每日.log", when="midnight", backupCount=7, delay=True)
            try:
                启用归档压缩(每日)
                print(每日.rotation_filename("每日.log.2026-01-01"))
            finally:
                每日.close()

            # 示例6：连续写入、触发轮转，再用标准 gzip 读取归档核对内容
            启用归档压缩(文件, 压缩级别=3)
            服务 = logging.Logger("巡检")
            服务.addHandler(文件)
            for 序号 in range(100):
                服务.info("第 %d 条巡检结果正常", 序号)
            with gzip.open(目录 / "服务.log.1.gz", "rt", encoding="utf-8") as 归档:
                print(归档.readline().strip())
        finally:
            文件.close()
