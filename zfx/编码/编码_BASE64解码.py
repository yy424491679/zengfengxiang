"""兼容历史模块名，复用 BASE64解码 的实现。"""

if __package__:
    from .BASE64解码 import BASE64解码 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("BASE64解码.py")))["BASE64解码"]


def 编码_BASE64解码(编码数据):
    """沿用 BASE64解码 的参数、结果及异常约定。"""
    return _实现(编码数据)


编码_BASE64解码.__doc__ = _实现.__doc__
