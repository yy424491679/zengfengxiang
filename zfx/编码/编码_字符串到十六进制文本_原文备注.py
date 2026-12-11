"""兼容历史模块名，复用 字符串到十六进制文本_原文备注 的实现。"""

if __package__:
    from .字符串到十六进制文本_原文备注 import 字符串到十六进制文本_原文备注 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("字符串到十六进制文本_原文备注.py")))["字符串到十六进制文本_原文备注"]


def 编码_字符串到十六进制文本_原文备注(text):
    """沿用 字符串到十六进制文本_原文备注 的参数、结果及异常约定。"""
    return _实现(text)


编码_字符串到十六进制文本_原文备注.__doc__ = _实现.__doc__
