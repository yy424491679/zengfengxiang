"""将成员更新写到同目录的新 ZIP，所有数据写完后再替换。"""

import copy
import shutil
from zipfile import ZIP_DEFLATED, ZipFile

from ._创建 import 创建
from ._成员 import 成员索引
from ._磁盘 import 磁盘


class 更新:
    @staticmethod
    def 执行(路径, 模式, 成员名, 来源=None):
        目标 = 磁盘.路径(路径)
        with 磁盘.互斥(目标):
            磁盘.校验文件(目标)
            状态 = 目标.stat()
            with 磁盘.暂存(目标, True) as 临时:
                with ZipFile(目标) as 旧:
                    索引 = 成员索引(旧.infolist())
                    删除集 = set() if 模式 == "添加" else 索引.选择(成员名)
                    新增 = 成员索引()
                    if 模式 != "删除":
                        源 = 磁盘.路径(来源)
                        if 源.samefile(目标) or 源.is_dir() and 目标.is_relative_to(源):
                            raise ValueError("不能将压缩包或包含该包的目录添加到自身")
                        名 = 源.name if 成员名 is None else 成员索引.规范(成员名)
                        if 模式 == "添加" and (名 in 索引.文件表 or 名 in 索引.目录):
                            raise FileExistsError(名)
                        创建.收集(新增, 源, 名, None, ())
                    保留 = [项 for 名, 项 in 索引.文件表.items() if 名 not in 删除集]
                    检查 = 成员索引(保留)
                    for 名, 路 in 新增.文件表.items():
                        检查.登记(名, 名 in 新增.目录, 路)
                    with ZipFile(临时, "w", compression=ZIP_DEFLATED, strict_timestamps=False) as 新:
                        新.comment = 旧.comment
                        for 项 in 保留:
                            with 旧.open(项) as 输入, 新.open(copy.copy(项), "w") as 输出:
                                shutil.copyfileobj(输入, 输出, 1024 * 1024)
                        创建.写成员(新, 新增)
                当前 = 目标.stat()
                if (状态.st_ino, 状态.st_size, 状态.st_mtime_ns) != (当前.st_ino, 当前.st_size, 当前.st_mtime_ns):
                    raise OSError("准备更新时原压缩包被其他程序修改，请重新执行")
        return str(目标)
