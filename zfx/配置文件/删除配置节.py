from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 删除配置节(路径: str | PathLike[str], 节名称: str, *, 编码: str = "utf-8") -> bool:
    """删除一个普通配置节及其显式键值，保留文件中的独立注释行。

    功能说明:
        只删除指定节，其他节以及 DEFAULT 保持原有设置。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        bool: 找到并删除返回 True；节或文件不存在、指定 DEFAULT 或提交失败时返回 False。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        with _文档.锁定(路径):
            文档 = _文档(路径, 编码)
            if not 文档.删除(节名称):
                return False
            文档.提交()
        return True
    except Exception as 错误:
        print(f"删除配置节失败：{错误}")
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：删除已停用的节")
        print(删除配置节(路径, "界面"))

        print("示例2：重复删除")
        print(删除配置节(路径, "界面"))

        print("示例3：默认继承区受到保护")
        print(删除配置节(路径, "DEFAULT"))

        print("示例4：缺少文件")
        print(删除配置节(目录 / "无.ini", "采集"))

        print("示例5：格式错误的原件保持完整")
        损坏 = 目录 / "损坏.ini"
        损坏.write_text("无节设置=1", encoding="utf-8")
        print(删除配置节(损坏, "采集"))

        print("示例6：应用场景：卸载模块后清理对应配置")
        已卸载模块 = ["同步", "采集"]
        for 名称 in 已卸载模块:
            if 删除配置节(路径, 名称):
                print("已经移除", 名称)
