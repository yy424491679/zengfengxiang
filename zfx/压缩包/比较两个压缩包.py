from __future__ import annotations

from os import PathLike
from zipfile import ZipFile


if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.压缩包"

from ._成员 import 成员索引


def 比较两个压缩包(旧压缩包: str | PathLike[str], 新压缩包: str | PathLike[str]) -> dict[str, list[str]]:
    """比较新旧两个 ZIP 中的成员路径和文件内容。

    功能说明:
        以内容为准，忽略压缩方式和时间戳。文件与目录类型改变也算修改，隐含的目录参与比较。

    Args:
        旧压缩包 (str | PathLike): 作为比较基准的 ZIP。
        新压缩包 (str | PathLike): 与基准比较的 ZIP。

    Returns:
        dict[str, list[str]]: 新增、修改、缺失三个清单，按成员相对路径排序。
    """
    with ZipFile(旧压缩包) as 旧, ZipFile(新压缩包) as 新:
        甲, 乙 = 成员索引(旧.infolist()), 成员索引(新.infolist())
        旧名, 新名 = set(甲.文件表) | 甲.目录, set(乙.文件表) | 乙.目录
        变化 = []
        for 名 in sorted(旧名 & 新名):
            if (名 in 甲.目录) != (名 in 乙.目录):
                变化.append(名)
            elif 名 not in 甲.目录:
                旧项, 新项 = 甲.文件表[名], 乙.文件表[名]
                if 旧项.file_size != 新项.file_size or 旧项.CRC != 新项.CRC:
                    变化.append(名)
                    continue
                with 旧.open(旧项) as 左, 新.open(新项) as 右:
                    for 块 in iter(lambda: 左.read(1024 * 1024), b""):
                        if 块 != 右.read(len(块)):
                            变化.append(名)
                            break
        return {"新增": sorted(新名 - 旧名), "修改": 变化, "缺失": sorted(旧名 - 新名)}


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from zipfile import ZipFile

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        来源 = 根 / "项目"
        来源.mkdir()
        说明 = 来源 / "说明.txt"
        说明.write_text("版本一", encoding="utf-8")
        (来源 / "备注.log").write_text("已启动", encoding="utf-8")
        包 = 根 / "项目.zip"
        with ZipFile(包, "w") as 样本:
            样本.write(说明, "文档/说明.txt")
            样本.writestr("编号.txt", "A01")
            样本.writestr("空目录/", b"")

        # 示例1：相同归档
        print(比较两个压缩包(包, 包))

        # 示例2：新包多了哪些文件
        新版 = 根 / "新版.zip"
        with ZipFile(新版, "w") as 新:
            新.writestr("新文件.ini", "启动=1")
            新.writestr("编号.txt", "A02")
        print(比较两个压缩包(包, 新版)["新增"])

        # 示例3：查看内容变化
        print(比较两个压缩包(包, 新版)["修改"])

        # 示例4：查看缺失项目
        print(比较两个压缩包(包, 新版)["缺失"])

        # 示例5：缺少比较对象
        try:
            比较两个压缩包(包, 根 / "无.zip")
        except FileNotFoundError as 错误:
            print(错误)

        # 示例6：生成版本交接摘要
        差异 = 比较两个压缩包(包, 新版)
        for 类别, 路径列表 in 差异.items():
            print(类别, len(路径列表), "项", 路径列表)
