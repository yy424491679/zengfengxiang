from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 读取配置节(路径: str | PathLike[str], 节名称: str, *, 编码: str = "utf-8") -> dict[str, str] | None:
    """读取一个 INI 节的全部设置，按文件中的键名大小写返回字典。

    功能说明:
        包括从 DEFAULT 继承的项，展开 %(键名)s 引用。节名称区分大小写，查询键时忽略大小写。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        dict[str, str] | None: 成功时返回字典，空节没有继承项时为 {}。文件或节不存在、配置语法或插值无效时返回 None。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        return _文档(路径, 编码).节值(节名称)
    except Exception as 错误:
        print(f"读取配置节失败：{错误}")
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：读出一节设置")
        print(读取配置节(路径, "采集"))

        print("示例2：读取缺失的节")
        print(读取配置节(路径, "邮件"))

        print("示例3：查看继承的默认项")
        print(读取配置节(路径, "DEFAULT"))

        print("示例4：保留文件中的键名大小写")
        print(读取配置节(路径, "界面")["Theme"])

        print("示例5：坏文件会报告失败")
        损坏 = 目录 / "错误.ini"
        损坏.write_text("没有节头", encoding="utf-8")
        print(读取配置节(损坏, "界面"))

        print("示例6：应用场景：将采集设置整理为启动摘要")
        设置 = 读取配置节(路径, "采集")
        if 设置 is not None:
            print(f"{设置['Label']} 模式，共 {设置['Workers']} 个工作线程")
