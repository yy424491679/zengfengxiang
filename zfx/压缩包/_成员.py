"""ZIP 名称、目录索引及跨平台规则匹配。"""

import fnmatch
import stat


class 成员索引:
    保留名称 = {"CON", "NUL", "AUX", "PRN", "CONIN$", "CONOUT$"} | {
        前缀 + 序号 for 前缀 in ("COM", "LPT") for 序号 in "123456789¹²³"
    }
    def __init__(self, 条目=()):
        self.文件表 = {}
        self.目录 = set()
        self.拼写 = {}
        for 项 in 条目:
            名 = 项.orig_filename
            类型 = stat.S_IFMT(项.external_attr >> 16)
            if 类型 not in (0, stat.S_IFREG, stat.S_IFDIR) or 项.external_attr & 0x400:
                raise ValueError(f"不支持链接或特殊文件：{名!r}")
            if 类型 == stat.S_IFDIR and not 名.endswith("/"):
                raise ValueError(f"目录成员缺少结尾斜线：{名!r}")
            self.登记(名, 名.endswith("/"), 项)

    @staticmethod
    def 规范(名):
        if not isinstance(名, str) or not 名:
            raise ValueError("成员名必须是非空相对路径")
        名 = 名.removesuffix("/")
        for 段 in 名.split("/"):
            if (not 段 or 段 in {".", ".."} or 段.endswith((" ", "."))
                    or any(ord(c) < 32 or c in '<>:"\\|?*' for c in 段)
                    or 段.split(".")[0].rstrip(" ").upper() in 成员索引.保留名称):
                raise ValueError(f"成员名称不能安全地映射到文件系统：{名!r}")
        return 名

    def 登记(self, 名, 是目录, 值):
        名 = self.规范(名)
        if 名 in self.文件表:
            raise ValueError(f"包内成员名称重复：{名}")
        段 = 名.split("/")
        for i in range(1, len(段) + 1):
            路径 = "/".join(段[:i])
            if self.拼写.setdefault(路径.casefold(), 路径) != 路径:
                raise ValueError(f"成员名称大小写冲突：{路径}")
            if i < len(段) or 是目录:
                if 路径 in self.文件表 and 路径 not in self.目录:
                    raise ValueError(f"文件与目录冲突：{路径}")
                self.目录.add(路径)
            elif 路径 in self.目录:
                raise ValueError(f"文件与目录冲突：{路径}")
        self.文件表[名] = 值

    def 选择(self, 名单):
        if 名单 is None:
            raise TypeError("请指定成员名称")
        名单 = [名单] if isinstance(名单, str) else list(名单)
        根 = {self.规范(名) for 名 in 名单}
        缺少 = 根 - self.文件表.keys() - self.目录
        if 缺少:
            raise KeyError(f"找不到成员：{sorted(缺少)}")
        return {名 for 名 in self.文件表 if any(名 == 项 or 名.startswith(项 + "/") for 项 in 根)}

    @staticmethod
    def 规则表(规则):
        项目 = (规则,) if isinstance(规则, str) else tuple(规则)
        if any(not isinstance(项, str) or not 项 for 项 in 项目):
            raise ValueError("匹配规则必须是非空字符串")
        return 项目

    @staticmethod
    def 匹配(名, 是目录, 规则):
        # 无斜线路径匹配任一层同名项目；末尾斜线只匹配目录及其后代。
        段 = 名.split("/")
        for 式 in 规则:
            目录式 = 式.endswith("/")
            式 = 式.rstrip("/")
            for 长 in range(1, len(段) + 1):
                if 目录式 and 长 == len(段) and not 是目录:
                    continue
                值 = "/".join(段[:长]) if "/" in 式 else 段[长 - 1]
                if fnmatch.fnmatchcase(值, 式):
                    return True
        return False

    def 文件(self, 名):
        名 = self.规范(名)
        if 名 in self.目录:
            raise IsADirectoryError(名)
        return self.文件表[名]
