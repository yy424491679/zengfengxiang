import os
from os import PathLike
from pathlib import Path
import stat
from tempfile import NamedTemporaryFile

import requests

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from ..文件._提交 import _提交
from ..文件._Windows访问权限 import 复制Windows访问权限
from .._HTTP传输 import 执行请求


def 下载文件(
    网址: str, 保存路径: str | PathLike, *, 覆盖: bool = True, 块大小: int = 65536,
    允许空文件: bool = False, **选项,
) -> Path:
    """将整个网址资源（包括图片）分块保存到指定文件。

    功能说明:
        收到完整内容后才替换目标。

    Args:
        网址 (str): 要请求的资源地址，包含 http:// 或 https://。
        保存路径 (str | PathLike): 保存结果的完整文件路径，包含文件名。
        覆盖 (bool): 目标文件已存在时是否允许替换。
        块大小 (int): 每次从网络读取的字节数，须为正整数。
        允许空文件 (bool): 是否将零字节的响应保存为文件。
        **选项 (Any): 传给请求入口的关键字选项，例如 params、headers、会话或超时设置。

    Returns:
        Path: 成功返回 pathlib.Path。读取流中断、内容长度不符或写入失败时会清理暂存并保留原件。
        覆盖普通文件时，在 Windows 上先将原文件的访问权限应用到空暂存文件，
        在 POSIX 系统上保留原文件的读、写、执行权限位。
        完整响应若声明未压缩的 Content-Length，还会核对实际字节数。未知长度按连接结束判断。
        网络、文件系统错误向上抛出，调用者可根据异常类型决定稍后是否重新下载。

    Notes:
        保存路径应包含文件名，缺失的父目录会自动创建。块大小是每次读取的字节数。
        覆盖=False 时，如已有同名文件或另一个下载先完成，抛出 FileExistsError。
        允许空文件默认 False，得到空内容会抛出 ValueError。可通过 params、headers、会话等
        选项配置请求。函数自动使用流式 GET 并要求成功状态；不支持部分下载（206）。
    """
    if type(块大小) is not int or 块大小 < 1:
        raise ValueError("块大小必须为正整数")
    if type(覆盖) is not bool or type(允许空文件) is not bool:
        raise TypeError("覆盖、允许空文件必须是布尔值")
    if "stream" in 选项 or "检查状态" in 选项:
        raise TypeError("下载文件自动流式读取并检查状态，请勿设置 stream 或 检查状态")
    目标 = Path(保存路径)
    if 目标.is_dir():
        raise IsADirectoryError(目标)
    if not 覆盖 and (目标.exists() or 目标.is_symlink()):
        raise FileExistsError(目标)
    目标.parent.mkdir(parents=True, exist_ok=True)
    暂存 = None
    try:
        with 执行请求("GET", 网址, stream=True, **选项) as 响应:
            if 响应.status_code == 206 or "Content-Range" in 响应.headers:
                raise ValueError("收到部分响应，无法保存为完整文件")
            模式 = None
            if 覆盖:
                try:
                    原模式 = 目标.lstat().st_mode
                except FileNotFoundError:
                    pass
                else:
                    if stat.S_ISREG(原模式):
                        模式 = stat.S_IMODE(原模式)
            with NamedTemporaryFile(dir=目标.parent, delete=False) as 文件:
                暂存 = Path(文件.name)
                if 模式 is not None and os.name == "nt":
                    复制Windows访问权限(目标, 暂存)
                for 块 in 响应.iter_content(chunk_size=块大小):
                    文件.write(块)
                写入量 = 文件.tell()
            if 写入量 == 0 and not 允许空文件:
                raise ValueError("收到空文件，原文件已保留")
            长度 = 响应.headers.get("Content-Length")
            可核对长度 = (响应.headers.get("Content-Encoding", "identity").lower() == "identity"
                     and "Transfer-Encoding" not in 响应.headers)
            if 长度 is not None and 可核对长度:
                if int(长度) != 写入量:
                    raise OSError("响应的 Content-Length 与实际下载字节数不同")
        if 模式 is not None and os.name == "posix":
            暂存.chmod(模式 & 0o777)
        _提交(暂存, 目标, 覆盖)
        暂存 = None
        return 目标
    finally:
        if 暂存 is not None:
            暂存.unlink(missing_ok=True)


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    地址 = "https://example.invalid/cover.jpg"
    响应 = requests.Response()
    响应.status_code = 200
    响应._content_consumed = True
    with TemporaryDirectory() as 目录, patch.object(requests, "request", return_value=响应):
        根 = Path(目录)
        # 示例1：保存一张示例封面
        响应._content = b"cover"
        print(下载文件(地址, 根 / "cover.jpg").read_bytes())
        # 示例2：自动创建子目录
        print(下载文件(地址, 根 / "备份" / "cover.jpg").name)
        # 示例3：已有文件时跳过并报告
        try:
            下载文件(地址, 根 / "cover.jpg", 覆盖=False)
        except FileExistsError:
            print("已有封面")
        # 示例4：默认保住原件
        响应._content = b""
        try:
            下载文件(地址, 根 / "cover.jpg")
        except ValueError:
            print("收到空内容，原封面仍可使用")
        # 示例5：业务确实允许 0 字节文件
        print(下载文件(地址, 根 / "空白", 允许空文件=True).stat().st_size)
        # 示例6：为两个频道分别归档封面，记录下载大小
        响应._content = b"preview"
        for 频道 in ("小说", "科技"):
            路径 = 下载文件(地址, 根 / 频道 / "封面.jpg", params={"category": 频道})
            print(频道, 路径.stat().st_size)

