"""选定成员并完成路径、容量、冲突检查后再写入目标。"""

import os
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path
from zipfile import ZipFile

from ..文件._提交 import _提交
from ._成员 import 成员索引
from ._磁盘 import 磁盘


class 解压:
    class 还原失败(OSError):
        """系统也拒绝还原时，保留同卷暂存区供人工恢复。"""

    @staticmethod
    @contextmanager
    def 工作目录(父):
        路径 = Path(tempfile.mkdtemp(prefix=".zfx-unzip-", dir=父))
        保留 = False
        try:
            yield 路径
        except 解压.还原失败:
            保留 = True
            raise
        finally:
            if not 保留:
                shutil.rmtree(路径)

    @staticmethod
    def 执行(包路径, 目录, 冲突, 上限, *, 名单=None, 规则=None):
        if 冲突 not in ("报错", "跳过", "覆盖"):
            raise ValueError("冲突处理可填 报错、跳过 或 覆盖")
        if 上限 is not None and (isinstance(上限, bool) or not isinstance(上限, int) or 上限 < 0):
            raise ValueError("最大解压字节数应为非负整数或 None")
        根 = 磁盘.路径(目录)
        磁盘.检查链接(根)
        if 根.exists() and not 根.is_dir():
            raise NotADirectoryError(根)
        源 = 磁盘.路径(包路径)
        with 磁盘.互斥(根), ZipFile(源) as 包:
            索引 = 成员索引(包.infolist())
            if 名单 is not None:
                选中 = 索引.选择(名单)
            elif 规则 is not None:
                模式 = 成员索引.规则表(规则)
                选中 = {名 for 名 in 索引.文件表 if 成员索引.匹配(名, 名 in 索引.目录, 模式)}
            else:
                选中 = 索引.文件表.keys()

            写入 = []
            目录集 = {根}
            总字节 = 0
            for 名, 项 in 索引.文件表.items():
                if 名 not in 选中:
                    continue
                目标 = 根.joinpath(*名.split("/"))
                磁盘.检查链接(目标)
                父 = 目标 if 名 in 索引.目录 else 目标.parent
                while 父 != 根:
                    目录集.add(父)
                    父 = 父.parent
                if 名 in 索引.目录:
                    continue
                if 目标.exists():
                    磁盘.校验文件(目标)
                    if 目标.samefile(源):
                        raise ValueError("解压目标与正在读取的 ZIP 相同")
                    if 冲突 == "报错":
                        raise FileExistsError(目标)
                    if 冲突 == "跳过":
                        continue
                总字节 += 项.file_size
                if 上限 is not None and 总字节 > 上限:
                    raise ValueError("选定文件超过最大解压字节数")
                写入.append((项, 目标))
            for 父 in 目录集:
                if 父.exists() and not 父.is_dir():
                    raise NotADirectoryError(父)

            # 在同一卷上暂存；CRC 或磁盘写入失败时，目标中已有文件还没有变动。
            暂存父级 = 根
            while not 暂存父级.exists():
                if 暂存父级 == 暂存父级.parent:
                    raise FileNotFoundError(f"找不到目标目录所在的磁盘或共享位置：{根}")
                目录集.add(暂存父级)
                暂存父级 = 暂存父级.parent
            with 解压.工作目录(暂存父级) as 工作区:
                for i, (项, _) in enumerate(写入):
                    with 包.open(项) as 输入, (工作区 / str(i)).open("wb") as 输出:
                        shutil.copyfileobj(输入, 输出, 1024 * 1024)
                已创建, 提交表 = [], []
                try:
                    for 父 in sorted(目录集, key=lambda p: len(p.parts)):
                        磁盘.检查链接(父)
                        if not 父.is_dir():
                            父.mkdir()
                            已创建.append(父)
                    for i, (_, 目标) in enumerate(写入):
                        磁盘.检查链接(目标)
                        备份 = None
                        if 目标.exists():
                            磁盘.校验文件(目标)
                            if 冲突 == "跳过":
                                continue
                            if 冲突 == "报错":
                                raise FileExistsError(目标)
                            备份 = 工作区 / f"原件{i}"
                            os.replace(目标, 备份)
                            提交表.append((目标, 备份))
                        _提交(工作区 / str(i), 目标, False)
                        if 备份 is None:
                            提交表.append((目标, None))
                except BaseException:
                    待恢复 = []
                    for 目标, 备份 in reversed(提交表):
                        try:
                            if 备份 is None:
                                目标.unlink(missing_ok=True)
                            else:
                                os.replace(备份, 目标)
                        except OSError as 错误:
                            待恢复.append(f"{备份 or '待移除文件'} -> {目标}（{错误}）")
                    for 父 in reversed(已创建):
                        try:
                            父.rmdir()
                        except OSError as 错误:
                            待恢复.append(f"待清理的目录 {父}（{错误}）")
                    if 待恢复:
                        raise 解压.还原失败(f"还原未完成，保留了 {工作区}：" + "；".join(待恢复))
                    raise
        return [str(目标) for 目标, _ in 提交表]
