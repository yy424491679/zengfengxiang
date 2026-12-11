from __future__ import annotations

from collections.abc import Mapping
from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 补齐默认配置(路径: str | PathLike[str], 默认配置: Mapping[str, Mapping[str, object]], *, 编码: str = "utf-8") -> int | None:
    """为一个或多个配置节补上缺少的键，保留用户已有的值。

    功能说明:
        先处理 DEFAULT 的设置。已有空字符串、0、False 和从 DEFAULT 继承的键都算已设置。再次运行同一批默认设置时返回 0。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        默认配置 (Mapping[str, Mapping[str, object]]): 外层键为节名，内层字典提供各键的默认值。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        int | None: 返回实际新增的键数，完整配置返回 0；格式或写入失败返回 None，原文件保持完整。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        if not isinstance(默认配置, Mapping):
            raise TypeError("默认配置应为按节分组的字典")
        with _文档.锁定(路径):
            文档 = _文档(路径, 编码, 可新建=True)
            新增数 = 文档.更新("DEFAULT", 默认配置.get("DEFAULT", {}), 仅补缺=True)
            for 节, 各项 in 默认配置.items():
                if 节 != "DEFAULT":
                    新增数 += 文档.更新(节, 各项, 仅补缺=True)
            文档.提交()
        return 新增数
    except Exception as 错误:
        print(f"补齐默认配置失败：{错误}")
        return None


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：只补缺少的键")
        print(补齐默认配置(路径, {"采集": {"Workers": 8, "超时": 15}}))

        print("示例2：重复运行")
        print(补齐默认配置(路径, {"采集": {"超时": 15}}))

        print("示例3：已有继承值")
        print(补齐默认配置(路径, {"界面": {"Language": "en"}}))

        print("示例4：空设置")
        print(补齐默认配置(路径, {}))

        print("示例5：错误节内容不会覆盖原件")
        print(补齐默认配置(路径, {"采集": ["未提供键值"]}))

        print("示例6：应用场景：软件升级时合并两组新默认项")
        模板 = {"采集": {"超时": 10, "最大重试": 3}, "备份": {"启用": False, "周期": 7}}
        新增 = 补齐默认配置(路径, 模板)
        if 新增 is not None:
            print(f"已补充 {新增} 项设置，用户原有选择继续生效")
