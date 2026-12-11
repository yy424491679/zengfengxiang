from __future__ import annotations
import base64
from pathlib import Path
from tempfile import gettempdir


def _创建示例GIF图片文件() -> str:
    """在临时目录写入示例使用的小 GIF。

    功能说明:
        在临时目录写入示例使用的小 GIF，并返回它的文件路径。

    Returns:
        str: 临时目录中已写入的 GIF 文件路径。
    """
    图片路径 = Path(gettempdir()) / "zfx_父窗口_背景示例.gif"
    图片数据 = "R0lGODdhAQABAIAAAP///////ywAAAAAAQABAAACAkQBADs="
    图片路径.write_bytes(base64.b64decode(图片数据))
    return str(图片路径)


if __name__ == "__main__":
    # 示例1：查看临时路径
    位置 = Path(_创建示例GIF图片文件())
    print(位置)

    # 示例2：查看文件名
    print(Path(_创建示例GIF图片文件()).name)

    # 示例3：查看大小
    print(Path(_创建示例GIF图片文件()).stat().st_size)

    # 示例4：识别文件头
    print(Path(_创建示例GIF图片文件()).read_bytes()[:3])

    # 示例5：核对重复生成的路径
    print(_创建示例GIF图片文件() == str(位置))

    # 示例6：应用场景，先检查图片再用于背景示例
    示例图 = Path(_创建示例GIF图片文件())
    if 示例图.is_file() and 示例图.read_bytes().startswith(b"GIF"):
        print("可作为演示背景", 示例图.name)
