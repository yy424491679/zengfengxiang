"""共享配置项写入流程，保留已有 UTF-8 文件的字节序标记。"""

import codecs
import configparser
import threading
from io import TextIOWrapper

from ..文件._原子文本 import 原子文本写入


_配置写锁 = threading.Lock()


def 写入配置(路径, 节名称, 配置项名称, 值, 编码):
    try:
        with _配置写锁:
            配置 = configparser.ConfigParser()
            try:
                输入文件 = open(路径, "rb")
            except FileNotFoundError:
                print(f"配置文件不存在：{路径}，将自动创建新文件。")
            else:
                with 输入文件:
                    if 编码 == "utf-8" and 输入文件.read(3) == codecs.BOM_UTF8:
                        编码 = "utf-8-sig"
                    输入文件.seek(0)
                    with TextIOWrapper(输入文件, encoding=编码) as 文本:
                        配置.read_file(文本)

            if not 配置.has_section(节名称):
                配置.add_section(节名称)
            配置.set(节名称, 配置项名称, str(值))
            with 原子文本写入(路径, 编码) as 文件:
                配置.write(文件)
        return True
    except Exception as 异常信息:
        print(f"写入配置文件失败：{异常信息}")
        return False
