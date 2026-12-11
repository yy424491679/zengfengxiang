from __future__ import annotations
import os
from pathlib import Path
from typing import Iterable


def _生成附加文件参数(附加文件: dict[str, str] | Iterable[tuple[str, str]] | None) -> list[str]:
    """为要随程序携带的资源生成命令行参数。

    功能说明:
        把资源路径和包内目录转换为 PyInstaller 可以识别的附加文件参数。

    Args:
        附加文件 (dict[str, str] | Iterable[tuple[str, str]] | None): 源路径与打包内目标目录的映射。

    Returns:
        list[str]: 交替包含 --add-data 和对应路径参数；无资源时返回空列表。

    Raises:
        FileNotFoundError: 指定的资源文件或目录不存在。
        ValueError: 资源在包内的目标目录为空。
    """
    if not 附加文件:
        return []

    分隔符 = ";" if os.name == "nt" else ":"
    参数列表: list[str] = []
    文件项目 = 附加文件.items() if isinstance(附加文件, dict) else 附加文件

    for 源路径, 目标目录 in 文件项目:
        源文件 = Path(源路径).expanduser().resolve()
        if not 源文件.exists():
            raise FileNotFoundError(f"找不到附加文件或目录: {源文件}")

        目标 = str(目标目录).strip()
        if not 目标:
            raise ValueError(f"附加文件 {源文件} 的目标目录不能为空")

        参数列表.extend(["--add-data", f"{源文件}{分隔符}{目标}"])

    return 参数列表


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        文件 = 根目录 / "订单.txt"
        文件.write_text("已付款\n", encoding="utf-8")
        空文件 = 根目录 / "空.txt"
        空文件.touch()
        缺失 = 根目录 / "不存在.txt"
        print("示例1：指定一个资源文件")
        print(_生成附加文件参数({str(文件): "data"}))

        print("示例2：使用成对列表")
        print(_生成附加文件参数([(str(空文件), "assets")]))

        print("示例3：没有附加资源")
        print(_生成附加文件参数(None))

        print("示例4：资源路径不存在")
        try:
            _生成附加文件参数({str(缺失): "assets"})
        except FileNotFoundError as 错误:
            print(错误)

        print("示例5：包内目录为空")
        try:
            _生成附加文件参数({str(文件): ""})
        except ValueError as 错误:
            print(错误)

        print("示例6：应用场景：为报告程序收集模板与字典")
        资源 = {str(文件): "templates", str(空文件): "dictionary"}
        print(_生成附加文件参数(资源))
