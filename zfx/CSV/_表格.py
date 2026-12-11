"""CSV 的行解析、列对齐和提交逻辑。"""

import codecs
import csv
import os
from collections import Counter
from collections.abc import Iterable, Mapping
from contextlib import contextmanager
from itertools import chain
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import RLock

from zfx.文件._原子文本 import 原子文本写入
from zfx.文件._提交 import _提交


class 表格:
    """一份文件的格式设置。只在操作期间打开文件。"""

    _写锁 = RLock()

    def __init__(self, 路径, 编码, 分隔符):
        self.路径 = Path(路径)
        codecs.lookup(编码)
        self.编码 = 编码
        if not isinstance(分隔符, str) or len(分隔符) != 1 or 分隔符 in '"\r\n\0':
            raise ValueError("分隔符必须是一个字符，不能是双引号、换行符或空字符")
        self.分隔符 = 分隔符

    @staticmethod
    def 正整数(值, 名称):
        if isinstance(值, bool) or not isinstance(值, int) or 值 < 1:
            raise ValueError(f"{名称}必须是正整数")

    @staticmethod
    def 核对表头(值):
        if isinstance(值, (str, bytes, Mapping)):
            raise TypeError("表头应为一组列名")
        名称 = list(值)
        if not 名称 or any(not isinstance(项, str) or not 项.strip() for 项 in 名称):
            raise ValueError("表头为空或存在空列名")
        重复 = [项 for 项, 数 in Counter(名称).items() if 数 > 1]
        if 重复:
            raise ValueError(f"表头存在重复列名：{重复!r}")
        return 名称

    def 原始记录(self, 流):
        读头 = csv.reader(流, delimiter=self.分隔符, strict=True)
        while True:
            起点 = 读头.line_num + 1
            try:
                行 = next(读头)
            except StopIteration:
                return
            except csv.Error as 错:
                raise ValueError(f"{self.路径} 第 {起点} 行起的 CSV 记录格式有误：{错}") from 错
            if 行:  # 空白物理行不构成记录；引号内的空串、换行仍保留。
                yield 起点, 行

    @contextmanager
    def 打开表(self, 有表头=True):
        with self.路径.open(encoding=self.编码, newline="") as 流:
            行流 = self.原始记录(流)
            首条 = next(行流, None)
            if 首条 is None:
                yield [], iter(())
                return
            行号, 首行 = 首条
            if 有表头:
                try:
                    self.核对表头(首行)
                except ValueError as 错:
                    raise ValueError(f"{self.路径} 第 {行号} 行：{错}") from 错
            数据流 = 行流 if 有表头 else chain([首条], 行流)

            def 逐条核对():
                for 位置, 数据 in 数据流:
                    if len(数据) != len(首行):
                        raise ValueError(f"{self.路径} 第 {位置} 行有 {len(数据)} 列，预期 {len(首行)} 列")
                    yield 数据

            yield 首行 if 有表头 else [], 逐条核对()

    def 读行(self, 有表头):
        with self.打开表(有表头) as (表头, 行流):
            for 行 in 行流:
                yield dict(zip(表头, 行)) if 有表头 else 行

    @staticmethod
    def 组装(记录, 表头, 原首行=None):
        if isinstance(记录, (str, bytes, Mapping)):
            raise TypeError("多行数据请传入记录列表或迭代器")
        行流 = iter(记录)
        终止 = object()
        第一条 = next(行流, 终止)
        列 = 表格.核对表头(表头) if 表头 is not None else None
        if 原首行 is not None:
            if 列 is not None and 列 != 原首行:
                raise ValueError(f"指定表头与已有文件不一致：已有 {原首行!r}，传入 {列!r}")
            if isinstance(第一条, Mapping):
                列 = 表格.核对表头(原首行)
        if 列 is None and isinstance(第一条, Mapping):
            列 = 表格.核对表头(list(第一条))
        预期列数 = len(原首行) if 原首行 is not None else len(列) if 列 is not None else None

        def 逐条对齐():
            nonlocal 预期列数
            if 第一条 is 终止:
                return
            for 序号, 行 in enumerate(chain([第一条], 行流), 1):
                if isinstance(行, Mapping):
                    if 列 is None:
                        raise ValueError(f"第 {序号} 条是字典，请提供表头或从第一条开始传字典")
                    缺少 = [键 for 键 in 列 if 键 not in 行]
                    多出 = [键 for 键 in 行 if 键 not in 列]
                    if 缺少 or 多出:
                        raise ValueError(f"第 {序号} 条字段不匹配，缺少 {缺少!r}，多出 {多出!r}")
                    数据 = [行[键] for 键 in 列]
                else:
                    if isinstance(行, (str, bytes, set, frozenset)) or not isinstance(行, Iterable):
                        raise TypeError(f"第 {序号} 条应为字典或有序的一行数据")
                    数据 = list(行)
                if not 数据:
                    raise ValueError(f"第 {序号} 条记录没有任何列")
                if 预期列数 is None:
                    预期列数 = len(数据)
                if len(数据) != 预期列数:
                    raise ValueError(f"第 {序号} 条有 {len(数据)} 列，预期 {预期列数} 列")
                yield 数据

        return 列, 逐条对齐()

    def 写到流(self, 流, 列名, 记录):
        写头 = csv.writer(流, delimiter=self.分隔符)
        if 列名 is not None:
            写头.writerow(列名)
        数量 = 0
        for 行 in 记录:
            写头.writerow(行)
            数量 += 1
        return 数量

    def 整表写(self, 记录, 表头):
        列, 行流 = self.组装(记录, 表头)
        with self._写锁, 原子文本写入(self.路径, self.编码, 换行="") as 输出:
            return self.写到流(输出, 列, 行流)

    @staticmethod
    @contextmanager
    def 追加锁(文件):
        # Windows 锁定位于文件末尾以外，读取已有表头时无需释放；关闭文件也会释放锁。
        if os.name == "nt":
            import msvcrt
            锁位置 = 1 << 48
            文件.seek(锁位置)
            msvcrt.locking(文件.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                文件.seek(锁位置)
                msvcrt.locking(文件.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(文件, fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(文件, fcntl.LOCK_UN)

    def 追加(self, 记录, 表头):
        # 仅复制本批数据。先在临时片段里校验完，再写到文件尾。
        with self._写锁, TemporaryDirectory(prefix=".zfx-csv-", dir=self.路径.parent) as 临时:
            片段 = Path(临时) / "批次.csv"
            if not self.路径.exists():
                # 先独立生成完整内容，再以不覆盖的方式发布；若另一个进程先建表，
                # 从片段逐行重读，按胜出的表头重新对齐。
                列, 新行 = self.组装(记录, 表头)
                with 片段.open("w", encoding=self.编码, newline="") as 输出:
                    数量 = self.写到流(输出, 列, 新行)
                try:
                    _提交(片段, self.路径, False)
                except FileExistsError:
                    with self.路径.open("r+b", buffering=0) as 文件, self.追加锁(文件):
                        暂存 = 表格(片段, self.编码, self.分隔符)
                        return self.附到已有(文件, 暂存.读行(列 is not None), 表头, Path(临时) / "追加.csv")
                return 数量
            with self.路径.open("r+b", buffering=0) as 文件, self.追加锁(文件):
                return self.附到已有(文件, 记录, 表头, 片段)

    def 附到已有(self, 文件, 记录, 表头, 片段):
        文件.seek(0, os.SEEK_END)
        原长度 = 文件.tell()
        编码名 = codecs.lookup(self.编码).name
        文件.seek(0)
        前缀 = 文件.read(4)
        实际编码 = 编码名
        if 编码名 == "utf-8-sig" and 原长度:
            实际编码 = "utf-8"
        elif 编码名 in {"utf-16", "utf-32"} and 原长度:
            位数 = 编码名[-2:]
            for 顺序 in ("LE", "BE"):
                if 前缀.startswith(getattr(codecs, "BOM_UTF" + 位数 + "_" + 顺序)):
                    实际编码 = 编码名 + "-" + 顺序.lower()
                    break
            else:
                raise ValueError(f"原文件缺少 {编码名} 字节序标记")
        with self.路径.open(encoding=self.编码, newline="") as 输入:
            首条 = next(self.原始记录(输入), None)
        列, 新行 = self.组装(记录, 表头, 原首行=首条[1] if 首条 else None)
        with 片段.open("w", encoding=实际编码, newline="") as 输出:
            数量 = self.写到流(输出, 列 if 首条 is None else None, 新行)
        if not 数量 and (首条 or 列 is None):
            return 0
        分行 = b""
        if 首条 is not None:
            行尾编码 = 实际编码
            换行 = "\n".encode(行尾编码)
            回车 = "\r".encode(行尾编码)
            文件.seek(max(0, 原长度 - max(len(换行), len(回车))))
            if not 文件.read().endswith((换行, 回车)):
                分行 = "\r\n".encode(行尾编码)
        文件.seek(原长度)
        try:
            with 片段.open("rb") as 输入:
                for 块 in chain([分行], iter(lambda: 输入.read(1024 * 1024), b"")):
                    剩余 = memoryview(块)
                    while 剩余:
                        写入数 = os.write(文件.fileno(), 剩余)
                        if 写入数 <= 0:
                            raise OSError("追加 CSV 时没有写入数据")
                        剩余 = 剩余[写入数:]
        except BaseException:
            os.ftruncate(文件.fileno(), 原长度)
            raise
        return 数量
