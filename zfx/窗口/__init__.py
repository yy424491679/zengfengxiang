"""基于 Tk 的桌面窗口和控件。运行图形示例需要桌面会话。

可从 zfx.窗口 导入父窗口、子窗口，以及按钮、标签、表格、单选框、多行文本框、
分组框、复选框、进度条、控件、列表框、目录、输入框、文件、下拉框和信息框。
例如用下列代码创建带按钮的窗口并进入事件循环。

    from zfx.窗口 import 父窗口, 按钮

    窗口 = 父窗口.创建("示例", "320x160")
    if 窗口 is not None:
        按钮.添加(窗口, "关闭", 窗口.destroy)
        父窗口.启动(窗口)

按钮点击、延时执行和循环执行都接收无参数回调。延时和循环间隔以毫秒计，
循环执行成功后返回任务编号，可传给同一窗口的停止循环执行。
"""

from importlib import import_module as _导入模块
from typing import TYPE_CHECKING as _TYPE_CHECKING

# 编辑器查看源码时也能识别分类；运行时按下方规则加载。
if _TYPE_CHECKING:
    from . import 下拉框 as 下拉框
    from . import 信息框 as 信息框
    from . import 分组框 as 分组框
    from . import 列表框 as 列表框
    from . import 单选框 as 单选框
    from . import 复选框 as 复选框
    from . import 多行文本框 as 多行文本框
    from . import 按钮 as 按钮
    from . import 控件 as 控件
    from . import 文件 as 文件
    from . import 标签 as 标签
    from . import 目录 as 目录
    from . import 表格 as 表格
    from . import 输入框 as 输入框
    from . import 进度条 as 进度条

from . import 子窗口 as 子窗口
from . import 父窗口 as 父窗口

# 原有的通配导入只包含这两个窗口分类。
__all__ = ["子窗口", "父窗口"]

_控件分类 = (
    "下拉框",
    "信息框",
    "分组框",
    "列表框",
    "单选框",
    "复选框",
    "多行文本框",
    "按钮",
    "控件",
    "文件",
    "标签",
    "目录",
    "表格",
    "输入框",
    "进度条",
)


def __getattr__(名称):
    """按名称加载一个窗口控件分类。

    功能说明:
        首次访问时导入分类并缓存到模块中。

    Args:
        名称 (str): 要按需加载的窗口控件分类名。

    Returns:
        ModuleType: 与名称对应的控件分类模块。

    Notes:
        未知名称抛出 AttributeError。
    """
    if 名称 not in _控件分类:
        raise AttributeError(f"模块 {__name__!r} 没有属性 {名称!r}")
    分类 = _导入模块("." + 名称, __name__)
    globals()[名称] = 分类
    return 分类


def __dir__():
    """列出窗口模块的可见名称。

    功能说明:
        合并已加载属性与可按需加载的控件分类，并按名称排序。

    Returns:
        list[str]: 供 dir() 和编辑器显示的名称列表。
    """
    return sorted(set(globals()) | set(_控件分类))
