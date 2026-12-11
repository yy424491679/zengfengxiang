from __future__ import annotations

from os import PathLike

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.配置文件"

from ._配置文档 import _文档


def 读取开关(路径: str | PathLike[str], 节名称: str, 配置项名称: str, 默认值: bool | None = None, *, 编码: str = "utf-8") -> bool | None:
    """把配置文件中的开关文本读成真正的 True 或 False。

    功能说明:
        识别 1/0、true/false、yes/no、on/off（忽略大小写），以及是/否、开/关、启用/禁用、开启/关闭、真/假。

    Args:
        路径 (str | PathLike[str]): INI 文件路径，支持字符串和 Path 对象。
        节名称 (str): 完整的节名称，区分大小写。
        配置项名称 (str): 要操作的键名，忽略大小写。
        默认值 (bool | None): 缺失或无效时返回的备用值，默认 None。
        编码 (str): 文件字符编码，默认 UTF-8 并识别已有 BOM。Windows 系统代码页可传 "mbcs"。

    Returns:
        bool | None: 命中合法写法时返回对应布尔值；缺项、未知值或读取失败时返回默认值。

    Notes:
        行首的 # 和 ; 可写注释。值内的 # 或 ; 前有空白时，后续内容作为行尾注释。
        %(键名)s 引用其他配置项，两个连续百分号表示一个字面百分号。
    """
    try:
        文本 = _文档(路径, 编码).配置.get(节名称, 配置项名称).strip().casefold()
        if 文本 in {"1", "true", "yes", "on", "是", "开", "启用", "开启", "真"}:
            return True
        if 文本 in {"0", "false", "no", "off", "否", "关", "禁用", "关闭", "假"}:
            return False
        return 默认值
    except Exception:
        return 默认值


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        目录 = Path(临时目录)
        路径 = 目录 / "设置.ini"
        路径.write_text("[DEFAULT]\nLanguage = zh\n[采集]\n; 日常任务设置\nEnabled = false  ; 是否启动\nWorkers: 4\nLabel = %(Language)s\n[界面]\nTheme = dark\n", encoding="utf-8")

        print("示例1：false 文本得到 False")
        print(读取开关(路径, "采集", "Enabled"))

        print("示例2：缺项的备用开关")
        print(读取开关(路径, "采集", "静音", 默认值=True))

        print("示例3：未知文字回退")
        print(读取开关(路径, "界面", "Theme"))

        print("示例4：中文写法")
        中文 = 目录 / "开关.ini"
        中文.write_text("[任务]\n备份=开启", encoding="utf-8")
        print(读取开关(中文, "任务", "备份"))

        print("示例5：文件不存在")
        print(读取开关(目录 / "无.ini", "任务", "启用", False))

        print("示例6：应用场景：按保存的开关决定是否自动启动")
        自动启动 = 读取开关(路径, "采集", "Enabled", 默认值=False)
        print("开始采集" if 自动启动 else "等待手动启动")
