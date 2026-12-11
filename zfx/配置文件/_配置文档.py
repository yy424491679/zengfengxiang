"""INI 文本编辑器。ConfigParser 负责校验和取值，物理行索引负责保留原格式。"""

from __future__ import annotations

import codecs
import configparser
import hashlib
import os
import re
import tempfile
import threading
from collections import defaultdict
from collections.abc import Mapping
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

from ..文件._原子文本 import 原子文本写入


@dataclass
class _配置项:
    名称: str
    首行: int
    前缀: str
    尾注: str
    缩进: str
    续行: list[int] = field(default_factory=list)


class _文档:
    _线程锁 = threading.Lock()
    _整节 = object()

    def __init__(self, 路径, 编码="utf-8", *, 可新建=False, 行尾注释=True):
        self.路径 = Path(路径)
        try:
            字节 = self.路径.read_bytes()
        except FileNotFoundError:
            if not 可新建:
                raise
            字节 = b""
        self.编码 = codecs.lookup(编码).name
        self.标记 = b""
        if self.编码 in ("utf-8", "utf-8-sig"):
            有标记 = 字节.startswith(codecs.BOM_UTF8)
            self.编码 = "utf-8-sig" if 有标记 or (self.编码 == "utf-8-sig" and not 字节) else "utf-8"
        elif self.编码 in ("utf-16", "utf-32") and 字节:
            # 指定字节序，同时把原始 BOM 作为字符写回，避免大端文件被改为小端。
            大端, 小端 = ((codecs.BOM_UTF16_BE, codecs.BOM_UTF16_LE) if self.编码 == "utf-16"
                        else (codecs.BOM_UTF32_BE, codecs.BOM_UTF32_LE))
            for 前导, 方向 in ((大端, "be"), (小端, "le")):
                if 字节.startswith(前导):
                    self.标记 = 前导
                    self.编码 += "-" + 方向
                    字节 = 字节[len(前导):]
                    break
        self.文本 = 字节.decode(self.编码)
        self.行尾注释 = 行尾注释
        self.配置 = self._解析(self.文本)
        self.行 = re.findall(r"[^\r\n]*(?:\r\n|\n|\r)|[^\r\n]+$", self.文本)
        换行 = re.search(r"\r\n|\r|\n", self.文本)
        self.换行 = 换行.group() if 换行 else os.linesep
        self.节首 = {}
        self.节末 = {}
        self.各项 = {}
        self.替换 = {}
        self.新增 = defaultdict(list)
        self.新节 = []
        self._建立索引()

    def _解析(self, 文本):
        配置 = configparser.ConfigParser(inline_comment_prefixes=("#", ";") if self.行尾注释 else None)
        配置.read_string(文本.replace("\r\n", "\n").replace("\r", "\n"), source=str(self.路径))
        return 配置

    def _分开尾注(self, 行):
        注释 = re.search(r"(?<!\S)[#;]", 行) if self.行尾注释 else None
        正文 = 行[:注释.start()] if 注释 else 行
        正文 = 正文.rstrip(" \t")
        return 正文, 行[len(正文):]

    def _建立索引(self):
        节 = None
        项 = None
        for 序号, 原行 in enumerate(self.行):
            实行 = 原行.rstrip("\r\n")
            if not 实行.strip() or 实行.lstrip().startswith(("#", ";")):
                continue
            内容, 尾注 = self._分开尾注(实行)
            缩进 = 内容[:len(内容) - len(内容.lstrip())]
            if 项 and len(缩进) > len(项.缩进):
                项.续行.append(序号)
                continue
            标头 = self.配置.SECTCRE.match(内容.strip())
            if 标头:
                if 节 is not None:
                    self.节末[节] = 序号
                节 = 标头["header"]
                self.节首[节] = 序号
                项 = None
                continue
            匹配 = re.match(r"^([^:=]+?)[ \t]*[:=][ \t]*", 内容)
            if 节 is None or not 匹配:
                raise ValueError(f"无法安全编辑第 {序号 + 1} 行")
            名称 = 匹配[1].strip()
            项 = _配置项(名称, 序号, 匹配[0], 尾注, 缩进)
            self.各项[节, 名称.lower()] = 项
        if 节 is not None:
            self.节末[节] = len(self.行)
        # 把新键放在尾部注释块之前，避免插到下一节的标题与它的说明之间。
        for 名称, 位置 in self.节末.items():
            while 位置 > self.节首[名称] + 1:
                末行 = self.行[位置 - 1].strip()
                if 末行 and not 末行.startswith(("#", ";")):
                    break
                位置 -= 1
            self.节末[名称] = 位置

    @staticmethod
    @contextmanager
    def 锁定(路径):
        # 不锁目标文件本身：原子替换会改变其文件身份。固定数量的锁文件避免无限增长。
        身份 = os.path.normcase(str(Path(路径).resolve())).encode("utf-8", "surrogatepass")
        锁名 = "zfx-ini-" + hashlib.sha256(身份).hexdigest()[:2] + ".lock"
        with _文档._线程锁, open(Path(tempfile.gettempdir()) / 锁名, "a+b") as 锁:
            锁.seek(0)
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(锁.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl
                fcntl.flock(锁, fcntl.LOCK_EX)
            yield

    def 节值(self, 节):
        项值 = dict(self.配置.items(节))
        名称 = {键: 项.名称 for (分组, 键), 项 in self.各项.items() if 分组 == "DEFAULT"}
        名称.update({键: 项.名称 for (分组, 键), 项 in self.各项.items() if 分组 == 节})
        return {名称[键]: 值 for 键, 值 in 项值.items()}

    def _更新旧项(self, 项, 值行):
        首行 = self.行[项.首行]
        换行 = 首行[len(首行.rstrip("\r\n")):] or self.换行
        前缀 = 项.前缀
        if self.行尾注释 and 值行[0].startswith(("#", ";")):
            前缀 = 前缀.rstrip(" \t")
        新行 = [前缀 + 值行[0] + 项.尾注]
        for 续值 in 值行[1:]:
            新行.append(项.缩进 + "\t" + 续值)
        self.替换[项.首行] = 换行.join(新行) + 换行
        for 序号 in 项.续行:
            续行 = self.行[序号]
            _, 尾注 = self._分开尾注(续行.rstrip("\r\n"))
            if 尾注.lstrip().startswith(("#", ";")):
                self.替换[序号] = 项.缩进 + 尾注 + (续行[len(续行.rstrip("\r\n")):] or 换行)
            else:
                self.替换[序号] = ""

    def 更新(self, 节, 设置, 仅补缺=False):
        if not isinstance(节, str) or not 节 or any(符 in 节 for 符 in "\r\n[]"):
            raise ValueError("节名称不能为空或含换行、方括号")
        if not isinstance(设置, Mapping):
            raise TypeError("设置应为键值字典")
        if not 设置:
            return 0
        if 节 not in self.节首 and 节 not in self.新节:
            if 节 != "DEFAULT":
                self.配置.add_section(节)
            self.新节.append(节)
        已见 = set()
        数量 = 0
        for 键, 新值 in 设置.items():
            if (not isinstance(键, str) or not 键 or 键 != 键.strip() or 键.startswith(("#", ";", "["))
                    or any(符 in 键 for 符 in "\r\n=:")):
                raise ValueError(f"无效的配置项名称：{键!r}")
            标准键 = 键.lower()
            if 标准键 in 已见:
                raise ValueError(f"同一批设置中键名重复：{键}")
            已见.add(标准键)
            if 仅补缺 and self.配置.has_option(节, 键):
                continue
            值行 = str(新值).replace("\r\n", "\n").replace("\r", "\n").split("\n")
            值行 = [行.strip() for 行 in 值行]
            值 = "\n".join(值行).rstrip()
            项 = self.各项.get((节, 标准键))
            if 项 and self.配置.get(节, 键, raw=True) == 值:
                continue
            self.配置.set(节, 键, 值)
            if 项:
                self._更新旧项(项, 值行)
            else:
                分隔 = " =" if self.行尾注释 and 值行[0].startswith(("#", ";")) else " = "
                self.新增[节].append(键 + 分隔 + (self.换行 + "\t").join(值行) + self.换行)
            数量 += 1
        return 数量

    def 删除(self, 节, 键=_整节):
        if 节 not in self.节首:
            return False
        if 键 is self._整节:
            if 节 == "DEFAULT":
                return False
            self.替换[self.节首[节]] = ""
            self.配置.remove_section(节)
            项组 = [项 for (分组, _), 项 in self.各项.items() if 分组 == 节]
        else:
            项 = self.各项.get((节, 键.lower()))
            if not 项:
                return False
            self.配置.remove_option(节, 键)
            项组 = [项]
        for 项 in 项组:
            for 序号 in (项.首行, *项.续行):
                self.替换[序号] = ""
        return True

    @staticmethod
    def _有效内容(配置):
        return {节: dict(配置.items(节, raw=True)) for 节 in 配置}

    def 提交(self):
        if not self.新增 and not self.替换 and not self.新节:
            return
        插入 = defaultdict(list)
        for 节, 位置 in self.节末.items():
            if 节 in self.新增:
                插入[位置].extend(self.新增[节])
        for 节 in self.新节:
            插入[len(self.行)].append(f"[{节}]" + self.换行)
            插入[len(self.行)].extend(self.新增.get(节, ()))
        片段 = []
        末段是新增或替换 = False
        for 序号 in range(len(self.行) + 1):
            if 序号 in 插入:
                if 片段 and not 片段[-1].endswith(("\n", "\r")):
                    片段.append(self.换行)
                片段.extend(插入[序号])
                末段是新增或替换 = True
            if 序号 < len(self.行):
                内容 = self.替换.get(序号, self.行[序号])
                if 内容:
                    片段.append(内容)
                    末段是新增或替换 = 序号 in self.替换
        新文本 = "".join(片段)
        if (末段是新增或替换 and self.文本 and not self.文本.endswith(("\r", "\n"))
                and 新文本.endswith(("\r", "\n"))):
            新文本 = re.sub(r"(?:\r\n|\r|\n)\Z", "", 新文本)
        if self._有效内容(self._解析(新文本)) != self._有效内容(self.配置):
            raise ValueError("新值无法无损表示为 INI 配置，请检查行首注释与缩进")
        if 新文本 != self.文本:
            with 原子文本写入(self.路径, self.编码, 换行="") as 文件:
                if self.标记:
                    文件.write("\ufeff")
                文件.write(新文本)
