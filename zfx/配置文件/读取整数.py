from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 读取整数(路径: str | PathLike[str], 节名称: str, 配置项名称: str, 默认值: int | None = None, *, 编码: str = "utf-8") -> int | None:
    """读取一个配置项并转换为十进制整数，缺失或格式错误时使用默认值。

    功能说明:
        支持负数、前导零以及 DEFAULT 继承和插值。小数和普通文本会使用默认值。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        配置项名称 (str): 要操作的键名，忽略大小写。
        默认值 (int | None): 缺失或无效时返回的备用值，默认 None。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        int | None: 合法值返回整数；未找到、解析失败或无法转换时原样返回默认值。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        return _文档(路径, 编码).配置.getint(节名称, 配置项名称)
    except Exception:
        return 默认值


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：读取线程数量")
        print(读取整数(路径, "采集", "Workers"))

        print("示例2：忽略键名大小写")
        print(读取整数(路径, "采集", "WORKERS"))

        print("示例3：缺项时使用默认数字")
        print(读取整数(路径, "采集", "超时", 10))

        print("示例4：文本内容不能当作整数")
        print(读取整数(路径, "采集", "Label", -1))

        print("示例5：缺失文件")
        print(读取整数(目录 / "无.ini", "采集", "Workers"))

        print("示例6：应用场景：限制用户填写的并发数")
        并发数 = 读取整数(路径, "采集", "Workers", 默认值=2)
        print("实际启动线程数", min(32, max(1, 并发数)))
