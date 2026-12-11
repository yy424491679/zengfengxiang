"""兼容历史模块名，复用 十六进制文本到字符串 的实现。"""

if __package__:
    from .十六进制文本到字符串 import 十六进制文本到字符串 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("十六进制文本到字符串.py")))["十六进制文本到字符串"]


def 编码_十六进制文本到字符串(hex_text):
    """沿用 十六进制文本到字符串 的参数、结果及异常约定。"""
    return _实现(hex_text)


编码_十六进制文本到字符串.__doc__ = _实现.__doc__
