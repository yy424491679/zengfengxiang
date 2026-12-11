"""中文工具库。导入分类时才加载该分类及其依赖。"""

from importlib import import_module as _导入模块
from typing import TYPE_CHECKING as _TYPE_CHECKING

# 编辑器查看源码时也能识别分类；运行时按下方规则加载。
if _TYPE_CHECKING:
    from . import CSV as CSV
    from . import html as html
    from . import http as http
    from . import json as json
    from . import mysql as mysql
    from . import mysqlx as mysqlx
    from . import playwright as playwright
    from . import 元组 as 元组
    from . import 公共API as 公共API
    from . import 列表 as 列表
    from . import 压缩包 as 压缩包
    from . import 多线程 as 多线程
    from . import 多进程 as 多进程
    from . import 字典 as 字典
    from . import 常量 as 常量
    from . import 打印 as 打印
    from . import 数学 as 数学
    from . import 文件 as 文件
    from . import 文本 as 文本
    from . import 文本处理 as 文本处理
    from . import 文本文件 as 文本文件
    from . import 日志 as 日志
    from . import 时间 as 时间
    from . import 目录 as 目录
    from . import 窗口 as 窗口
    from . import 类型转换 as 类型转换
    from . import 系统 as 系统
    from . import 编码 as 编码
    from . import 网页协议 as 网页协议
    from . import 谷歌填表 as 谷歌填表
    from . import 进程 as 进程
    from . import 邮件IMAP as 邮件IMAP
    from . import 邮件POP3 as 邮件POP3
    from . import 配置文件 as 配置文件

# 保留原有通配导入范围。Playwright 可用独立的可选依赖安装。
__all__ = [
    "CSV",
    "html",
    "http",
    "json",
    "mysql",
    "mysqlx",
    "元组",
    "公共API",
    "列表",
    "压缩包",
    "多线程",
    "多进程",
    "字典",
    "常量",
    "打印",
    "数学",
    "文件",
    "文本",
    "文本处理",
    "文本文件",
    "日志",
    "时间",
    "目录",
    "窗口",
    "类型转换",
    "系统",
    "编码",
    "网页协议",
    "谷歌填表",
    "进程",
    "邮件IMAP",
    "邮件POP3",
    "配置文件",
]


def __getattr__(名称):
    """第一次访问某个分类时加载并缓存其模块。

    功能说明:
        例如访问 zfx.日志 时才导入日志分类，后续访问复用同一个模块。

    Args:
        名称 (str): 要读取的分类名称。

    Returns:
        ModuleType: 对应的分类模块。

    Raises:
        AttributeError: 没有该名称的公共分类。
    """
    if 名称 not in __all__ and 名称 != "playwright":
        raise AttributeError(f"模块 {__name__!r} 没有属性 {名称!r}")
    分类 = _导入模块("." + 名称, __name__)
    globals()[名称] = 分类
    return 分类


def __dir__():
    """列出顶层模块当前可见的属性和分类名称。

    功能说明:
        dir(zfx) 会同时显示尚未加载的分类，方便交互式查看。

    Returns:
        list[str]: 排序后的属性名称。
    """
    return sorted(set(globals()) | set(__all__) | {"playwright"})
