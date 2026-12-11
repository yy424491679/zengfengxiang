from __future__ import annotations
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Dict, Optional, Union
from urllib.parse import urlsplit, unquote

import requests


def 图片下载(
        url: str,
        保存路径: Optional[str] = None,
        保存目录: Optional[str] = None,
        文件名: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        cookies: Optional[Dict[str, str]] = None,
        timeout: Union[int, float] = 15,
        verify: bool = True,
        proxies: Optional[Dict[str, str]] = None,
        chunk_size: int = 1024 * 64,
        覆盖: bool = True,
) -> Optional[str]:
    """
    功能说明:
        按块下载图片，完整收到非空内容后保存到目标文件。

    参数：
        url：图片网址。
        保存路径：指定目标文件，可使用相对路径或绝对路径。优先于保存目录和文件名。
        保存目录：未指定保存路径时使用，默认当前工作目录。
        文件名：未指定时取网址路径中的文件名，取不到时使用 image。
        headers、cookies、proxies：交给 requests 的请求头、Cookie 和代理配置。
        timeout：连接和读取的超时设置，默认 15 秒。
        verify：是否验证 HTTPS 证书，默认为 True。
        chunk_size：每块读取的字节数，默认 65536。
        覆盖：默认为 True；设为 False 时，若目标已存在则直接返回其路径。

    返回值：
        收到 HTTP 2xx 和非空响应、写入成功后，返回路径字符串。参数无效、空响应、
        请求或写入失败时返回 None。下载中断时，同名旧文件保持完整。

    示例：
        图片下载("https://example.com/cover.png", 保存目录="下载", 覆盖=False)
    """
    if not isinstance(url, str) or not url.strip():
        return None

    临时路径 = None
    try:
        if 保存路径 and isinstance(保存路径, str) and 保存路径.strip():
            最终路径 = Path(保存路径)
        else:
            目录 = Path(保存目录) if 保存目录 else Path.cwd()

            if 文件名 and isinstance(文件名, str) and 文件名.strip():
                名称 = 文件名.strip()
            else:
                # 从 URL 提取文件名
                try:
                    路径部分 = urlsplit(url).path
                    名称 = Path(unquote(路径部分)).name or "image"
                except Exception:
                    名称 = "image"

            最终路径 = 目录 / 名称

        # 确保目录存在
        最终路径.parent.mkdir(parents=True, exist_ok=True)

        # 已存在且不允许覆盖
        if 最终路径.exists() and not 覆盖:
            return str(最终路径)

        with requests.get(
                url=url,
                headers=headers,
                cookies=cookies,
                timeout=timeout,
                verify=verify,
                proxies=proxies,
                stream=True,
                allow_redirects=True,
        ) as 响应:
            # 非 2xx 直接视为失败
            if not (200 <= getattr(响应, "status_code", 0) < 300):
                return None

            with NamedTemporaryFile(dir=最终路径.parent, delete=False) as 临时文件:
                临时路径 = 临时文件.name
                for 块 in 响应.iter_content(chunk_size=chunk_size):
                    if 块:
                        临时文件.write(块)
                if 临时文件.tell() == 0:
                    return None

        if 覆盖:
            os.replace(临时路径, 最终路径)
        else:
            # 其他下载可能在本次请求期间完成，原子创建目标可以保留先完成的文件。
            try:
                if os.name == "nt":
                    os.rename(临时路径, 最终路径)
                else:
                    os.link(临时路径, 最终路径)
            except FileExistsError:
                pass
        return str(最终路径)
    except Exception:
        return None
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
        响应.iter_content.return_value = [b"image"]
        print(图片下载(网址, 保存目录=目录, 文件名="cover.png"))

    # 示例2：保存带中文的文件名
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.iter_content.return_value = [b"image"]
        图片下载(网址, 保存目录=目录, 文件名="书单封面.png")
        print((Path(目录) / "书单封面.png").is_file())

    # 示例3：空响应体
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.iter_content.return_value = [b""]
        print(图片下载(网址, 保存目录=目录, 文件名="empty.png"))

    # 示例4：服务拒绝请求
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 403
        响应.iter_content.return_value = [b""]
        print(图片下载(网址, 保存目录=目录, 文件名="cover.png"))

    # 示例5：网络中断保留旧文件
    with TemporaryDirectory() as 目录, patch("requests.get", side_effect=ConnectionError("模拟断线")):
        路径 = Path(目录) / "cover.png"
        路径.write_bytes(b"old")
        print(图片下载(网址, 保存目录=目录, 文件名="cover.png"), 路径.read_bytes())

    # 示例6：建立封面缓存并检查文件大小
    with TemporaryDirectory() as 目录, patch("requests.get", return_value=响应):
        响应.status_code = 200
        响应.iter_content.return_value = [b"sample-image"]
        结果 = 图片下载(网址, 保存目录=目录, 文件名="cover.png", 覆盖=False)
        if 结果:
            路径 = Path(目录) / "cover.png"
            print({"文件名": 路径.name, "字节数": 路径.stat().st_size})
