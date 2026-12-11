from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 列出配置节(路径: str | PathLike[str], *, 编码: str = "utf-8") -> list[str] | None:
    """按出现顺序列出 INI 文件中的普通节名。

    功能说明:
        可以用节名生成界面下拉框；DEFAULT 是配置继承区，列表只包含普通节。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        list[str] | None: 成功时返回所有普通节名，空文件返回 []。读取或解析失败时返回 None。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        return _文档(路径, 编码).配置.sections()
    except Exception as 错误:
        print(f"列出配置节失败：{错误}")
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：列出普通节")
        print(列出配置节(路径))

        print("示例2：空配置")
        空表 = 目录 / "空.ini"
        空表.touch()
        print(列出配置节(空表))

        print("示例3：只有 DEFAULT")
        空表.write_text("[DEFAULT]\n模式=日常", encoding="utf-8")
        print(列出配置节(空表))

        print("示例4：读取 UTF-8 BOM")
        空表.write_text("[临时]\n", encoding="utf-8-sig")
        print(列出配置节(空表))

        print("示例5：文件不存在")
        print(列出配置节(目录 / "无.ini"))

        print("示例6：应用场景：生成按配置顺序排列的菜单")
        节名列表 = 列出配置节(路径)
        if 节名列表 is not None:
            for 编号, 名称 in enumerate(节名列表, 1):
                print(f"{编号}. {名称}")
