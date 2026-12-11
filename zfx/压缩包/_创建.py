"""创建归档前先确定全部来源和成员名称。"""

import stat
from zipfile import ZIP_DEFLATED, ZipFile

from ._成员 import 成员索引
from ._磁盘 import 磁盘


class 创建:
    @staticmethod
    def 收集(索引, 路, 名, 跳过, 规则):
        if 跳过 is not None and 路 == 跳过:
            return
        # 第一次遍历发生在临时 ZIP 创建之前，排除已有输出包。
        磁盘.检查链接(路)
        状态 = 路.stat()
        是目录 = stat.S_ISDIR(状态.st_mode)
        if 名 and 成员索引.匹配(名, 是目录, 规则):
            return
        if not 是目录 and not stat.S_ISREG(状态.st_mode):
            raise ValueError(f"只支持普通文件或目录：{路}")
        if 名:
            索引.登记(名, 是目录, 路)
        if 是目录:
            for 子 in sorted(路.iterdir(), key=lambda 项: 项.name):
                创建.收集(索引, 子, f"{名}/{子.name}" if 名 else 子.name, 跳过, 规则)

    @staticmethod
    def 写成员(包, 索引):
        for 名, 路 in 索引.文件表.items():
            磁盘.检查链接(路)
            if 名 in 索引.目录:
                if not 路.is_dir():
                    raise NotADirectoryError(路)
                包.writestr(名 + "/", b"")
            else:
                磁盘.校验文件(路)
                包.write(路, 名)

    @staticmethod
    def 执行(来源, 输出, 规则, 覆盖, 类型, 顶层=True, 成员名=None):
        输出 = 磁盘.路径(输出)
        规则 = 成员索引.规则表(规则)
        索引 = 成员索引()
        with 磁盘.互斥(输出):
            for 源 in 来源:
                路 = 磁盘.路径(源)
                if 路 == 输出 or (输出.exists() and 路.exists() and 路.samefile(输出)):
                    raise ValueError("输出包不能和来源相同")
                if 类型 == "目录" and not 路.is_dir():
                    raise NotADirectoryError(路)
                if 类型 == "文件":
                    磁盘.校验文件(路)
                名 = 路.name if 成员名 is None else 成员索引.规范(成员名)
                if not 名 and 顶层:
                    raise ValueError("压缩磁盘根目录时请设置 保留顶层目录=False")
                创建.收集(索引, 路, 名 if 顶层 else "", 输出, 规则)
            with 磁盘.暂存(输出, 覆盖) as 临时:
                with ZipFile(临时, "w", compression=ZIP_DEFLATED, strict_timestamps=False) as 包:
                    创建.写成员(包, 索引)
        return str(输出)
