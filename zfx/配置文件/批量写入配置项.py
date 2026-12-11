from __future__ import annotations

from collections.abc import Mapping
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 批量写入配置项(路径: str | PathLike[str], 节名称: str, 设置: Mapping[str, object], *, 编码: str = "utf-8") -> bool:
    """一次将多项设置保存到同一节，保留原文件的注释、键名拼写和排版。

    功能说明:
        文件或节不存在时自动创建。相同键按忽略大小写匹配，更新保留分隔符和行尾注释。所有值先转为字符串，一起校验后提交。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        设置 (Mapping[str, object]): 当前节的键值字典，非文本值按 str() 保存。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        bool: 全部写入成功或设置为空时返回 True；参数、格式或写盘失败时返回 False，整批不提交。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        with _文档.锁定(路径):
            文档 = _文档(路径, 编码, 可新建=True)
            文档.更新(节名称, 设置)
            文档.提交()
        return True
    except Exception as 错误:
        print(f"批量写入配置项失败：{错误}")
        return False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：更新同一节的多个键")
        print(批量写入配置项(路径, "采集", {"workers": 6, "Enabled": True}))

        print("示例2：保留已有注释和大小写")
        print(批量写入配置项(路径, "采集", {"enabled": False}))
        print(路径.read_text(encoding="utf-8"))

        print("示例3：新建一个节")
        print(批量写入配置项(路径, "保存", {"目录": "备份"}))

        print("示例4：空字典无需写入")
        print(批量写入配置项(路径, "采集", {}))

        print("示例5：一批中键名冲突")
        print(批量写入配置项(路径, "采集", {"Port": 80, "port": 81}))

        print("示例6：应用场景：点击保存时提交整组采集参数")
        设置 = {"Workers": 8, "Enabled": "yes", "重试次数": 3}
        if 批量写入配置项(路径, "采集", 设置):
            print("已保存", len(设置), "项设置")
