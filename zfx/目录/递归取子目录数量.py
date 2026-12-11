from pathlib import Path


def 递归取子目录数量(目录路径: str) -> int:
    """
    递归获取指定目录下的全部子目录数量。

    功能说明：
        - 会统计当前目录下所有层级的子目录数量。
        - 不包含传入的目录本身。
        - 当路径不存在、不是目录或读取失败时，返回 -1。

    参数：
        目录路径 (str): 要统计的目录路径。

    返回值：
        int: 成功返回全部子目录数量；失败返回 -1。
    """
    try:
        目录对象 = Path(目录路径)
        if not 目录对象.exists() or not 目录对象.is_dir():
            return -1

        return sum(1 for 子项 in 目录对象.rglob('*') if 子项.is_dir())
    except Exception:
        return -1