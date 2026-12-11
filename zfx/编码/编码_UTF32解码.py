"""兼容历史模块名，复用 UTF32解码 的实现。"""

if __package__:
    from .UTF32解码 import UTF32解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("UTF32解码.py")))["UTF32解码"]


def 编码_UTF32解码(utf32_bytes):
    """沿用 UTF32解码 的参数、结果及异常约定。"""
    return _实现(utf32_bytes)


编码_UTF32解码.__doc__ = _实现.__doc__
