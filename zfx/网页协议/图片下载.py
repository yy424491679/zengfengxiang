import os
import shutil
from tempfile import NamedTemporaryFile

import requests


def 图片下载(图片链接, 保存目录, 图片名称):
    """
    功能说明:
        流式下载图片，保存到指定目录下的文件。

    参数：
        图片链接：要请求的图片网址。
        保存目录：本地目录，目录不存在时自动创建。
        图片名称：目标文件名，例如「封面.png」。

    返回值：
        收到 HTTP 200 并成功写入时返回 True，响应体为空时也视为成功。
        其他状态码、连接中断或文件写入失败时返回 False。

    使用说明：
        完成下载后才替换同名文件。按原始响应体保存，不检查图片格式。

    示例：
        图片下载("https://example.com/cover.png", "下载", "封面.png")
    """
    临时路径 = None
    try:
        os.makedirs(保存目录, exist_ok=True)
        文件路径 = os.path.join(保存目录, 图片名称)
        with requests.get(图片链接, stream=True) as 响应:
            if 响应.status_code != 200:
                return False
            with NamedTemporaryFile(dir=os.path.dirname(os.path.abspath(文件路径)), delete=False) as 临时文件:
                临时路径 = 临时文件.name
                shutil.copyfileobj(响应.raw, 临时文件)
        os.replace(临时路径, 文件路径)
        return True
    except Exception:
        return False
    finally:
        if 临时路径 is not None:
            try:
                os.unlink(临时路径)
            except OSError:
                pass


if __name__ == "__main__":
    from io import BytesIO
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import MagicMock, patch

    网址 = "https://example.org/cover.png"
    响应 = MagicMock()
    响应.__enter__.return_value = 响应

    # 示例1：下载示例封面
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.raw = BytesIO(b"image")
        print(图片下载(网址, 目录, "cover.png"))

    # 示例2：保存带中文的文件名
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.raw = BytesIO(b"image")
        图片下载(网址, 目录, "书单封面.png")
        print((Path(目录) / "书单封面.png").is_file())

    # 示例3：空响应体
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.raw = BytesIO(b"")
        print(图片下载(网址, 目录, "empty.png"))

    # 示例4：服务拒绝请求
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 403
        响应.raw = BytesIO(b"")
        print(图片下载(网址, 目录, "cover.png"))

    # 示例5：网络中断保留旧文件
    with TemporaryDirectory() as 目录, patch("requests.get", side_effect=ConnectionError("模拟断线")):
        路径 = Path(目录) / "cover.png"
        路径.write_bytes(b"old")
        print(图片下载(网址, 目录, "cover.png"), 路径.read_bytes())

    # 示例6：建立封面缓存并检查文件大小
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.raw = BytesIO(b"sample-image")
        结果 = 图片下载(网址, 目录, "cover.png")
        if 结果:
            路径 = Path(目录) / "cover.png"
            print({"文件名": 路径.name, "字节数": 路径.stat().st_size})
