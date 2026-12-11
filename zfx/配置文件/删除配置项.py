from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 删除配置项(路径: str | PathLike[str], 节名称: str, 配置项名称: str, *, 编码: str = "utf-8") -> bool:
    """删除当前节显式定义的一项设置，包括该值的续行。

    功能说明:
        键名忽略大小写，只存在于 DEFAULT 的继承项不会被删除。删掉覆盖值后，同名默认项会重新生效。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        配置项名称 (str): 要操作的键名，忽略大小写。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        bool: 找到并删除时返回 True；未找到、格式不正确或提交失败返回 False。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        with _文档.锁定(路径):
            文档 = _文档(路径, 编码)
            if not 文档.删除(节名称, 配置项名称):
                return False
            文档.提交()
        return True
    except Exception as 错误:
        print(f"删除配置项失败：{错误}")
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：删除已有键")
        print(删除配置项(路径, "采集", "Label"))

        print("示例2：同一键已经删除")
        print(删除配置项(路径, "采集", "Label"))

        print("示例3：保护另一个节的默认项")
        print(删除配置项(路径, "界面", "Language"))

        print("示例4：小写键匹配混合大小写")
        print(删除配置项(路径, "界面", "theme"))

        print("示例5：文件不存在")
        print(删除配置项(目录 / "无.ini", "界面", "Theme"))

        print("示例6：应用场景：清理旧版本不再使用的选项")
        过时键 = ["Enabled", "OldMode"]
        已清理 = [键 for 键 in 过时键 if 删除配置项(路径, "采集", 键)]
        print("移除的键", 已清理)
