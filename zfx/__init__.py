"""中文工具库。导入分类时才加载该分类及其依赖。"""

from importlib import import_module as _导入模块

# 保留原有通配导入范围。Playwright 可用独立的可选依赖安装。
__all__ = [
    "html", "http", "json", "mysqlx", "元组", "公共API", "列表", "多线程",
    "多进程", "字典", "常量", "打印", "数学", "文件", "文本处理", "文本文件",
    "时间", "目录", "窗口", "类型转换", "系统", "编码", "网页协议", "谷歌填表",
    "进程", "邮件IMAP", "邮件POP3", "配置文件",
]


def __getattr__(名称):
    if 名称 not in __all__ and 名称 != "playwright":
        raise AttributeError(f"模块 {__name__!r} 没有属性 {名称!r}")
    分类 = _导入模块("." + 名称, __name__)
    globals()[名称] = 分类
    return 分类


def __dir__():
    return sorted(set(globals()) | set(__all__) | {"playwright"})
