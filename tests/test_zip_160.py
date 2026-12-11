"""验证公开 ZIP 接口的目录结构、数据完整性和操作失败后的磁盘状态。"""

import multiprocessing
import stat
import tempfile
import unittest
import warnings
from pathlib import Path
from unittest.mock import patch
from zipfile import ZIP_BZIP2, BadZipFile, ZipFile, ZipInfo

from zfx import 压缩包


def _并发添加(包, 来源, 就绪, 开始):
    就绪.set()
    if not 开始.wait(20):
        raise RuntimeError("测试没有启动")
    压缩包.添加成员(包, 来源)


class ZIP测试(unittest.TestCase):
    def setUp(self):
        self.临时 = tempfile.TemporaryDirectory()
        self.addCleanup(self.临时.cleanup)
        self.根 = Path(self.临时.name)
        self.目录 = self.根 / "中文项目"
        self.目录.mkdir()
        self.源 = self.目录 / "说明.txt"
        self.源.write_text("内容", encoding="utf-8-sig")
        self.包 = self.根 / "归档.zip"
        self.目标 = self.根 / "解压"

    def 建包(self, 条目):
        with ZipFile(self.包, "w") as 包:
            for 名, 内容 in 条目:
                包.writestr(名, 内容)
        return self.包

    def test_创建读取校验及大小(self):
        压缩包.压缩文件(self.源, self.包, 成员名="资料/说明.txt")
        self.assertEqual(压缩包.列出成员(self.包), ["资料/说明.txt"])
        self.assertEqual(压缩包.读取包内文本(self.包, "资料/说明.txt"), "内容")
        self.assertEqual(压缩包.读取包内字节(self.包, "资料/说明.txt"), self.源.read_bytes())
        self.assertTrue(压缩包.校验完整性(self.包))
        self.assertTrue(压缩包.成员是否存在(self.包, "资料"))
        self.assertFalse(压缩包.成员是否存在(self.包, "资料/缺少.txt"))
        摘要 = 压缩包.获取压缩包信息(self.包)
        self.assertEqual((摘要["文件数"], 摘要["目录数"], 摘要["原始字节数"]),
                         (1, 1, self.源.stat().st_size))
        with self.assertRaises(IsADirectoryError):
            压缩包.读取包内文本(self.包, "资料")

    def test_排除及空目录以及输出位于源目录内(self):
        (self.目录 / "空").mkdir()
        (self.目录 / ".git").mkdir()
        (self.目录 / ".git" / "索引").touch()
        (self.目录 / "启动.log").touch()
        包 = self.目录 / "自存.zip"
        for 覆盖 in (False, True):
            压缩包.压缩目录(self.目录, 包, 保留顶层目录=False,
                        排除规则=["*.log", ".git/"], 覆盖=覆盖)
            self.assertEqual(set(压缩包.列出成员(包)), {"说明.txt", "空/"})
        压缩包.压缩目录(self.目录, self.包, 排除规则=["*.zip", "*.log", ".git/"])
        self.assertEqual(set(压缩包.列出成员(self.包)), {"中文项目/", "中文项目/说明.txt", "中文项目/空/"})

    def test_多个路径及覆盖失败保住原包(self):
        压缩包.压缩多个路径([], self.包)
        旧 = self.包.read_bytes()
        with self.assertRaises(FileExistsError):
            压缩包.压缩文件(self.源, self.包)
        with self.assertRaises(ValueError):
            压缩包.压缩多个路径([self.源, self.源], self.包, 覆盖=True)
        with self.assertRaises(FileNotFoundError):
            压缩包.压缩多个路径([self.源, self.根 / "缺失"], self.包, 覆盖=True)
        self.assertEqual(self.包.read_bytes(), 旧)
        压缩包.压缩文件(self.源, self.目录 / ".." / self.包.name, 覆盖=True)
        self.assertTrue(压缩包.成员是否存在(self.包, "说明.txt"))

    def test_单个目录子树和规则提取(self):
        self.建包([("甲/a.in", "A"), ("甲/b.log", "B"), ("乙/a.in", "C"), ("空/", "")])
        写出 = 压缩包.解压指定成员(self.包, ["甲/", "甲/a.in", "空"], self.目标)
        self.assertEqual({Path(项).relative_to(self.目标).as_posix() for 项 in 写出}, {"甲/a.in", "甲/b.log"})
        self.assertTrue((self.目标 / "空").is_dir())
        额外 = 压缩包.按规则解压(self.包, ["*.in"], self.目标, 冲突处理="跳过")
        self.assertEqual(额外, [str(self.目标 / "乙" / "a.in")])
        with self.assertRaises(KeyError):
            压缩包.解压指定成员(self.包, ["甲", "缺少"], self.根 / "不应出现")
        self.assertFalse((self.根 / "不应出现").exists())
        with self.assertRaises(TypeError):
            压缩包.解压指定成员(self.包, None, self.根 / "不应出现")

    def test_大小和冲突均在写入前解决(self):
        self.建包([("a", b"A"), ("z", b"Z")])
        self.目标.mkdir()
        (self.目标 / "z").write_bytes(b"OLD")
        with self.assertRaises(FileExistsError):
            压缩包.解压全部(self.包, self.目标)
        self.assertFalse((self.目标 / "a").exists())
        with self.assertRaises(ValueError):
            压缩包.解压全部(self.包, self.目标, 冲突处理="覆盖", 最大解压字节数=1)
        self.assertEqual((self.目标 / "z").read_bytes(), b"OLD")
        self.assertEqual(len(压缩包.解压全部(self.包, self.目标, 冲突处理="覆盖", 最大解压字节数=2)), 2)
        self.assertEqual((self.目标 / "z").read_bytes(), b"Z")

    def test_提交中途操作系统故障会恢复前面的目标(self):
        from zfx.压缩包 import _解压
        self.建包([("a", b"new-a"), ("b", b"new-b")])
        self.目标.mkdir()
        (self.目标 / "a").write_bytes(b"old-a")
        真提交 = _解压._提交
        def 模拟提交(源, 目标, 覆盖):
            if 目标.name == "b":
                raise PermissionError("目标被占用")
            真提交(源, 目标, 覆盖)
        with patch.object(_解压, "_提交", side_effect=模拟提交), self.assertRaises(PermissionError):
            压缩包.解压全部(self.包, self.目标, 冲突处理="覆盖")
        self.assertEqual((self.目标 / "a").read_bytes(), b"old-a")
        self.assertEqual([p.name for p in self.目标.iterdir()], ["a"])

    def test_不安全的归档无法解压(self):
        for 名 in ("../上级", "/根", "C:/绝对", "资料/流:1", "资料/CON.txt",
                   "资料/COM¹.ini", "资料//错", "资料/尾.", "资料/尾 ", "资料/星*"):
            with self.subTest(名=名):
                self.建包([("正常", b"ok"), (名, b"x")])
                self.assertFalse(压缩包.校验完整性(self.包))
                with self.assertRaises(ValueError):
                    压缩包.解压全部(self.包, self.目标)
                self.assertFalse(self.目标.exists())

    def test_二次还原受阻仍保留原件和具体位置(self):
        from zfx.压缩包 import _解压
        self.建包([("a", b"new-a")])
        self.目标.mkdir()
        (self.目标 / "a").write_bytes(b"original")
        真替换 = _解压.os.replace

        def 模拟还原受阻(源, 目标):
            if Path(源).name == "原件0":
                raise PermissionError("暂时拒绝还原")
            真替换(源, 目标)

        with patch.object(_解压.os, "replace", side_effect=模拟还原受阻), \
                patch.object(_解压, "_提交", side_effect=PermissionError("拒绝提交")), \
                self.assertRaisesRegex(OSError, "原件0") as 捕获:
            压缩包.解压全部(self.包, self.目标, 冲突处理="覆盖")
        留存, = self.目标.glob(".zfx-unzip-*/原件0")
        self.assertEqual(留存.read_bytes(), b"original")
        self.assertIn(str(留存), str(捕获.exception))

    def test_重复成员_同路径类型冲突_名称大小写冲突(self):
        for 名单 in (("名", "名"), ("a", "a/b"), ("a/b", "a"), ("A/a", "a/b")):
            with self.subTest(名单=名单), warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                self.建包([(名, "test") for 名 in 名单])
                self.assertFalse(压缩包.校验完整性(self.包))
                with self.assertRaises(ValueError):
                    压缩包.列出成员(self.包)
                self.assertFalse(self.目标.exists())

    def test_拒绝包内链接及重解析点(self):
        for 属性 in ((stat.S_IFLNK | 0o777) << 16, 0x400):
            项 = ZipInfo("跳转")
            项.create_system = 3
            项.external_attr = 属性
            self.建包([(项, b"elsewhere")])
            self.assertFalse(压缩包.校验完整性(self.包))
            with self.assertRaises(ValueError):
                压缩包.解压全部(self.包, self.目标)

    def test_更新保留注释_无关内容及空目录(self):
        self.建包([("保留/", b""), ("旧/资料", b"x")])
        with ZipFile(self.包, "a") as 包:
            包.comment = b"release"
        压缩包.添加成员(self.包, self.源, 成员名="新增/数据")
        压缩包.替换成员(self.包, "旧", self.目录)
        self.assertEqual(压缩包.读取包内字节(self.包, "新增/数据"), self.源.read_bytes())
        压缩包.删除成员(self.包, ["旧/", "新增"])
        with ZipFile(self.包) as 包:
            self.assertEqual(包.comment, b"release")
            self.assertEqual(包.namelist(), ["保留/"])

    def test_错误的更新不改动旧包(self):
        self.建包([("资料/说明", "旧")])
        旧 = self.包.read_bytes()
        with self.assertRaises(FileExistsError):
            压缩包.添加成员(self.包, self.源, 成员名="资料")
        with self.assertRaises(KeyError):
            压缩包.替换成员(self.包, "无", self.源)
        with self.assertRaises(KeyError):
            压缩包.删除成员(self.包, ["资料", "无"])
        self.assertEqual(self.包.read_bytes(), 旧)

    def test_校验区分坏包与文件系统错误(self):
        self.包.write_bytes(b"not zip")
        self.assertFalse(压缩包.校验完整性(self.包))
        with self.assertRaises(FileNotFoundError):
            压缩包.校验完整性(self.根 / "无")

    def test_数据损坏时不写出任何目标(self):
        self.建包([("a", b"first"), ("b", b"second")])
        self.包.write_bytes(self.包.read_bytes().replace(b"second", b"SECOND", 1))
        self.assertFalse(压缩包.校验完整性(self.包))
        with self.assertRaises(BadZipFile):
            压缩包.解压全部(self.包, self.目标)
        self.assertFalse(self.目标.exists())

    def test_比较基于内容而非压缩算法及时间(self):
        self.建包([("同", b"identical"), ("改", b"x"), ("删", b"d")])
        新 = self.根 / "新.zip"
        with ZipFile(新, "w", compression=ZIP_BZIP2) as 包:
            包.writestr("同", b"identical")
            包.writestr("改", b"y")
            包.writestr("增", b"n")
        self.assertEqual(压缩包.比较两个压缩包(self.包, 新), {"新增": ["增"], "修改": ["改"], "缺失": ["删"]})

    def test_两个独立进程同时添加均保留(self):
        self.建包([("原", "原")])
        环境 = multiprocessing.get_context("spawn")
        开始 = 环境.Event()
        标记 = [环境.Event(), 环境.Event()]
        工人 = [环境.Process(target=_并发添加, args=(self.包, 来源, 事件, 开始))
              for 来源, 事件 in zip((self.源, self.根 / "第二份"), 标记)]
        (self.根 / "第二份").write_bytes(b"two")
        try:
            for 子 in 工人:
                子.start()
            self.assertTrue(all(项.wait(20) for 项 in 标记))
            开始.set()
            for 子 in 工人:
                子.join(20)
                self.assertEqual(子.exitcode, 0)
        finally:
            开始.set()
            for 子 in 工人:
                if 子.pid and 子.is_alive():
                    子.terminate()
                    子.join(5)
        self.assertEqual(set(压缩包.列出成员(self.包)), {"原", "说明.txt", "第二份"})
