from __future__ import annotations

from typing import Optional

# 按文件运行下方示例时，也能找到同分类的函数。
if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    __package__ = "zfx.窗口.文件"

from .选择 import 选择


def 选择配置文件(标题: str = "选择配置文件", 初始目录: Optional[str] = None) -> str:
    """打开文件选择窗口。

    功能说明:
        打开文件选择窗口，只优先显示常见配置文件，适合选择 json、yaml、ini、toml 等文件。

    Args:
        标题 (str): 文件选择窗口标题。 默认值为 '选择配置文件'。
        初始目录 (str | None): 打开时默认显示的目录。

    Returns:
        str: 成功时返回配置文件路径。取消选择或失败时返回空字符串 ""。
    """
    return 选择(
        标题,
        初始目录=初始目录,
        文件类型=[
            ("常见配置文件", "*.json;*.yaml;*.yml;*.ini;*.toml;*.cfg;*.env"),
            ("JSON文件", "*.json"),
            ("INI文件", "*.ini"),
            ("所有文件", "*.*"),
        ],
    )


if __name__ == "__main__":
    from zfx.窗口 import 文件 as 文件模块

    # ===== 示例1：选择配置文件 =====
    print("结果:", 文件模块.选择配置文件())

    # ===== 示例2：指定窗口标题 =====
    print("结果:", 文件模块.选择配置文件("请选择程序配置"))

    # ===== 示例3：指定初始目录 =====
    print("结果:", 文件模块.选择配置文件("从源码目录选择配置", 初始目录=r"D:\Python源码"))

    # ===== 示例4：取消选择会返回空字符串 =====
    print("结果:", 文件模块.选择配置文件("可以点击取消测试"))

    # ===== 示例5：标题传数字也会转成文本 =====
    print("结果:", 文件模块.选择配置文件(123))

    # ===== 示例6：应用场景-选择要加载的软件配置 =====
    配置路径 = 文件模块.选择配置文件("请选择配置文件")
    if 配置路径:
        print("准备加载配置:", 配置路径)
