"""兼容历史模块名，复用 SHA512哈希 的实现。"""

if __package__:
    from .SHA512哈希 import SHA512哈希 as _实现
else:
    # 同时支持直接运行文件和按文件路径载入，不触发整个 zfx 包的初始化。
    from pathlib import Path
    from runpy import run_path

    _实现 = run_path(str(Path(__file__).with_name("SHA512哈希.py")))["SHA512哈希"]


def 编码_SHA512哈希(字符串):
    """沿用 SHA512哈希 的参数、结果及异常约定。"""
    return _实现(字符串)


编码_SHA512哈希.__doc__ = _实现.__doc__
