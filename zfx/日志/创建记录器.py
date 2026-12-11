"""为脚本或后台任务初始化一个具名日志记录器。"""

import logging
import sys
import threading
from logging.handlers import RotatingFileHandler
from pathlib import Path


def 创建记录器(名称: str, *, 级别: str | int = "INFO", 控制台: bool = True,
           文件路径: str | Path | None = None, 每卷字节数: int = 0, 保留份数: int = 5) -> logging.Logger:
    """创建可以向控制台、UTF-8 文件或两处同时写消息的记录器。

    功能说明:
        名称用于区分任务，避免使用其他库已占用的名字。同名同配置会取回原记录器；
        切换文件等初始化参数应先关闭再创建。运行中可单独调整级别或添加输出。
        记录器不向上级转发。控制台默认写标准错误流；目录不存在会自动建立。
        每卷字节数设为正数可按大小轮转，保留份数只计算旧文件。大小是近似阈值，
        多字节字符和单条很长的日志可能使文件超过阈值，单条消息不会拆分。
        多线程可共用记录器。多个进程写同一文件时请改用队列集中写入。

    Args:
        名称 (str): 记录器的名称，用来区分不同模块或任务来源。
        级别 (str | int): 日志严重程度，例如“信息”、WARNING 或对应的整数。
        控制台 (bool): 是否将日志同时写到标准错误流。
        文件路径 (str | Path | None): 要追加写入的文件路径；None 表示不挂载文件输出。
        每卷字节数 (int): 按大小分卷的近似字节阈值；0 关闭大小轮转。
        保留份数 (int): 最多保留的旧卷数量，不含当前正在写入的文件。

    Returns:
        logging.Logger: 已配置好的具名记录器；相同名称与创建配置会复用原对象。

    Raises:
        TypeError: 控制台开关不是布尔值。
        ValueError: 名称无效、级别或轮转参数不合法，或同名记录器已绑定冲突的配置。
        OSError: 无法建立父目录或打开目标文件。
    """
    if not isinstance(名称, str) or not 名称.strip() or 名称 == "root":
        raise ValueError("请提供非空名称，root 是根记录器的保留名称")
    if type(控制台) is not bool:
        raise TypeError("控制台应为 True 或 False")
    if isinstance(级别, str):
        中文级别 = {"调试": "DEBUG", "信息": "INFO", "警告": "WARNING", "错误": "ERROR", "严重": "CRITICAL", "未设置": "NOTSET"}
        级别 = 中文级别.get(级别, 级别.upper())
        级别 = logging.getLevelName(级别)
    if type(级别) is not int or 级别 < 0:
        raise ValueError("级别应为 DEBUG、INFO、WARNING、ERROR、CRITICAL 等名称或非负整数")
    if type(每卷字节数) is not int or 每卷字节数 < 0:
        raise ValueError("每卷字节数应为非负整数，0 表示不用大小轮转")
    if type(保留份数) is not int or 保留份数 < 0:
        raise ValueError("保留份数应为非负整数")
    if 每卷字节数 and (not 文件路径 or not 保留份数):
        raise ValueError("按大小轮转时必须提供文件路径，并至少保留一份旧文件")
    if 文件路径 is not None and not 文件路径:
        raise ValueError("文件路径不能为空")
    记录器 = logging.getLogger(名称)
    with vars(记录器).setdefault("_zfx_config_lock", threading.RLock()):
        # Windows 在其他线程正创建目录时可能为同一路径生成不同的扩展路径表示。
        路径 = Path(文件路径).resolve() if 文件路径 is not None else None
        初始设置 = (级别, 控制台, 路径, 每卷字节数, 保留份数 if 每卷字节数 else 0)
        已有设置 = getattr(记录器, "_zfx_initial_spec", None)
        if 已有设置 is not None:
            if 初始设置 != 已有设置:
                raise ValueError("同名记录器已有不同的初始化配置，可调整输出或先关闭再重新创建")
            return 记录器
        需要控制台 = 控制台
        需要文件 = 路径 is not None
        文件设置 = (0, None, 每卷字节数, None, 1, 保留份数 if 每卷字节数 else 0, False, "utf-8")
        for 现有 in 记录器.handlers:
            if 控制台 and isinstance(现有, logging.StreamHandler) and getattr(现有, "stream", None) is sys.stderr:
                if getattr(现有, "_zfx_console_spec", None) != (0, None):
                    raise ValueError("标准错误流已绑定其他输出，请使用独立名称或关闭该输出")
                需要控制台 = False
            if isinstance(现有, logging.FileHandler) and Path(现有.baseFilename).resolve() == 路径:
                if getattr(现有, "_zfx_file_spec", None) != 文件设置:
                    raise ValueError(f"文件已有不同配置的输出，请使用另一个路径或先关闭当前输出：{路径}")
                需要文件 = False

        格式 = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s %(message)s")
        新增 = []
        if 需要文件:
            路径.parent.mkdir(parents=True, exist_ok=True)
            if 每卷字节数:
                文件 = RotatingFileHandler(路径, maxBytes=每卷字节数, backupCount=保留份数, encoding="utf-8")
            else:
                文件 = logging.FileHandler(路径, encoding="utf-8")
            文件._zfx_file_spec = 文件设置
            新增.append(文件)
        if 需要控制台:
            终端 = logging.StreamHandler()
            终端._zfx_console_spec = (0, None)
            新增.append(终端)
        if not 新增 and not 记录器.handlers:
            # 防止没有输出时，错误消息仍被 logging 的兜底机制打印到 stderr。
            新增.append(logging.NullHandler())
        for 输出 in 新增:
            输出._zfx_owned = True
            输出.setFormatter(格式)
            记录器.addHandler(输出)
        记录器.setLevel(级别)
        记录器.propagate = False
        记录器._zfx_initial_spec = 初始设置
        return 记录器


if __name__ == "__main__":
    from tempfile import TemporaryDirectory

    # 示例1：在终端显示一条任务进度。
    运行 = 创建记录器("示例.运行")
    运行.info("任务已启动")
    # 示例2：再次初始化不会让同一行打印两次。
    print(创建记录器("示例.运行") is 运行)
    # 示例3：让没有输出目标的记录器保持安静。
    创建记录器("示例.预演", 控制台=False).warning("仅预演")
    # 示例4：开启调试输出。
    创建记录器("示例.调试", 级别="调试").debug("已读取第 1 页")
    # 示例5：用保留名称会报错。
    try:
        创建记录器("root")
    except ValueError as 异常:
        print(异常)
    # 示例6：同时在终端和磁盘查看任务进度，旧文件最多留两份。
    with TemporaryDirectory() as 目录:
        日志文件 = Path(目录) / "作业" / "采集.log"
        作业 = 创建记录器("示例.采集", 文件路径=日志文件, 每卷字节数=300, 保留份数=2)
        try:
            for 页 in range(1, 9):
                作业.info("第 %d 页已写入", 页)
            print([项.name for 项 in sorted(日志文件.parent.iterdir())])
        finally:
            for 输出 in 作业.handlers[:]:
                作业.removeHandler(输出)
                输出.close()
