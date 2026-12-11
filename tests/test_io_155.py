"""2.0.155 本地文件及线程回归。所有写入均在临时目录中完成。"""

import codecs
import errno
import hashlib
import importlib
import os
import threading
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from zfx import 多线程, 文件, 文本文件, 目录, 配置文件


class 本地文件回归(unittest.TestCase):
    def setUp(self):
        暂存 = TemporaryDirectory()
        self.addCleanup(暂存.cleanup)
        self.路径 = Path(暂存.name)

    def test_空路径不会删除当前目录(self):
        原目录 = Path.cwd()
        os.chdir(self.路径)
        try:
            标记 = self.路径 / "保留"
            标记.write_bytes(b"keep")
            self.assertFalse(目录.清空目录(""))
            self.assertFalse(目录.删除目录(""))
            self.assertEqual(标记.read_bytes(), b"keep")
            self.assertIn(str(标记), 目录.取目录下所有文件(""))
            self.assertTrue(目录.清空目录("."))
            self.assertEqual(目录.取目录下所有文件("."), [])
        finally:
            os.chdir(原目录)

    def test_同卷覆盖与失败保留原件(self):
        for 操作 in (文件.移动文件, 文件.重命名文件):
            with self.subTest(操作=操作.__name__):
                旧 = self.路径 / "源"
                新 = self.路径 / "目标"
                新.write_bytes(b"old")
                self.assertFalse(操作(旧, 新, True))
                self.assertEqual(新.read_bytes(), b"old")
                self.assertFalse(操作(新, 新, True))
                self.assertEqual(新.read_bytes(), b"old")
                旧.write_bytes(b"new")
                self.assertFalse(操作(旧, 新))
                self.assertEqual(旧.read_bytes(), b"new")
                self.assertEqual(新.read_bytes(), b"old")
                self.assertTrue(操作(旧, 新, True))
                self.assertFalse(旧.exists())
                self.assertEqual(新.read_bytes(), b"new")
                self.assertTrue(操作(新, 旧))
                旧.unlink()

    def test_跨卷完整提交和复制中断(self):
        实现 = importlib.import_module("zfx.文件._安全移动")
        源 = self.路径 / "源"
        目标 = self.路径 / "目标"
        源.write_bytes(b"whole")
        目标.write_bytes(b"existing")
        原提交 = 实现._提交

        def 跨卷(起点, 终点, 覆盖):
            if 起点 == 源:
                raise OSError(errno.EXDEV, "模拟跨卷")
            原提交(起点, 终点, 覆盖)

        def 复制中断(起点, 终点, **参数):
            Path(终点).write_bytes(b"partial")
            raise OSError("模拟复制中断")

        with patch.object(实现, "_提交", side_effect=跨卷):
            with patch.object(实现.shutil, "copy2", side_effect=复制中断):
                self.assertFalse(文件.移动文件(源, 目标, True))
            self.assertEqual(源.read_bytes(), b"whole")
            self.assertEqual(目标.read_bytes(), b"existing")
            self.assertFalse(文件.重命名文件(源, 目标, True))
            self.assertTrue(文件.移动文件(源, 目标, True))
        self.assertEqual(目标.read_bytes(), b"whole")
        self.assertEqual(list(self.路径.iterdir()), [目标])

    def test_跨卷复制期间源路径被占用(self):
        实现 = importlib.import_module("zfx.文件._安全移动")
        原提交 = 实现._提交
        复制 = 实现.shutil.copy2
        源 = self.路径 / "源"
        目标 = self.路径 / "目标"

        def 模拟跨卷(起点, 终点, 覆盖):
            if 终点 == 目标 and Path(起点).name in ("源", "原件"):
                raise OSError(errno.EXDEV, "跨卷")
            原提交(起点, 终点, 覆盖)

        for 中断 in (False, True):
            with self.subTest(中断=中断):
                源.write_bytes(b"original")
                目标.write_bytes(b"old-target")

                def 并发复制(起点, 终点, **参数):
                    复制(起点, 终点, **参数)
                    源.write_bytes(b"new-source")
                    if 中断:
                        raise OSError("复制中断")

                with patch.object(实现, "_提交", side_effect=模拟跨卷), \
                        patch.object(实现.shutil, "copy2", side_effect=并发复制):
                    self.assertEqual(文件.移动文件(源, 目标, True), not 中断)
                self.assertEqual(源.read_bytes(), b"new-source")
                self.assertEqual(目标.read_bytes(), b"old-target" if 中断 else b"original")
                原件列表 = list(self.路径.glob("zfx-移动待恢复-*/原件"))
                if 中断:
                    self.assertEqual(len(原件列表), 1)
                    self.assertEqual(原件列表[0].read_bytes(), b"original")
                else:
                    self.assertEqual(原件列表, [])

    def test_跨卷复制期间出现同名目标(self):
        实现 = importlib.import_module("zfx.文件._安全移动")
        原提交 = 实现._提交
        源 = self.路径 / "源"
        目标 = self.路径 / "目标"
        源.write_bytes(b"original")

        def 并发提交(起点, 终点, 覆盖):
            if 终点 == 目标 and Path(起点).name in ("源", "原件"):
                raise OSError(errno.EXDEV, "跨卷")
            if 终点 == 目标:
                目标.write_bytes(b"concurrent")
            原提交(起点, 终点, 覆盖)

        with patch.object(实现, "_提交", side_effect=并发提交):
            self.assertFalse(文件.移动文件(源, 目标))
        self.assertEqual(目标.read_bytes(), b"concurrent")
        self.assertEqual(源.read_bytes(), b"original")
        self.assertEqual(set(self.路径.iterdir()), {源, 目标})

    def test_文本提交成功不清理重新使用的临时名(self):
        文件名 = self.路径 / "列表"
        被复用 = []
        替换 = os.replace

        def 其他任务复用(起点, 终点):
            替换(起点, 终点)
            Path(起点).write_bytes(b"concurrent")
            被复用.append(Path(起点))

        with patch("os.replace", side_effect=其他任务复用):
            self.assertTrue(文本文件.保存列表到文本(文件名, ["测试"]))
        self.assertEqual(被复用[0].read_bytes(), b"concurrent")
        self.assertEqual(文件名.read_text(encoding="utf-8"), "测试\n")

    def test_配置编码标记插值与默认值(self):
        配置 = self.路径 / "设置.ini"
        for 标记 in (b"", codecs.BOM_UTF8):
            with self.subTest(标记=标记):
                配置.write_bytes(标记 + "[配置]\na=旧值\nb=%(a)s\n".encode())
                self.assertEqual(配置文件.读配置项_UTF8(配置, "配置", "B"), "旧值")
                self.assertTrue(配置文件.写配置项_UTF8(配置, "配置", "A", "新值"))
                self.assertEqual(配置.read_bytes().startswith(codecs.BOM_UTF8), bool(标记))
                self.assertEqual(配置文件.读配置项_UTF8(配置, "配置", "b"), "新值")
                哨兵 = object()
                self.assertIs(配置文件.读配置项_UTF8(配置, "配置", "无", 哨兵), 哨兵)

    def test_配置转换或提交异常保留原文件(self):
        配置 = self.路径 / "设置.ini"
        原字节 = b"[a]\r\none=old\r\n[b]\r\ntwo=keep\r\n"
        配置.write_bytes(原字节)
        with redirect_stdout(StringIO()):
            self.assertFalse(配置文件.写配置项_UTF8(配置, "a", "one", "\ud800"))
            self.assertEqual(配置.read_bytes(), 原字节)
            with patch("os.replace", side_effect=PermissionError):
                self.assertFalse(配置文件.写配置项_UTF8(配置, "b", "two", "new"))
        self.assertEqual(配置.read_bytes(), 原字节)
        self.assertEqual(list(self.路径.iterdir()), [配置])

    @unittest.skipUnless(os.name == "nt", "ANSI 编码使用 Windows 系统代码页")
    def test_ANSI正常写入及提交失败(self):
        配置 = self.路径 / "配置.ini"
        配置.write_bytes(b"[group]\nkey=old\n")
        self.assertTrue(配置文件.写配置项_ANSI(配置, "group", "key", "new"))
        self.assertEqual(配置文件.读配置项_ANSI(配置, "group", "key"), "new")
        原字节 = 配置.read_bytes()
        with redirect_stdout(StringIO()), patch("os.replace", side_effect=PermissionError):
            self.assertFalse(配置文件.写配置项_ANSI(配置, "group", "key", "later"))
        self.assertEqual(配置.read_bytes(), 原字节)

    def test_并发写入不同配置项(self):
        配置 = self.路径 / "配置.ini"
        配置.write_bytes(b"[s]\n")
        def 写入(序号):
            return 配置文件.写配置项_UTF8(配置, "s", str(序号), 序号)
        self.assertTrue(all(多线程.限并发执行任务(写入, range(16), 4)))
        for i in range(16):
            self.assertEqual(配置文件.读配置项_UTF8(配置, "s", str(i)), str(i))

    def test_文本列表写入原子性(self):
        目标 = self.路径 / "新目录" / "文本"
        self.assertTrue(文本文件.保存列表到文本(目标, ["甲", 3]))
        原字节 = 目标.read_bytes()
        self.assertEqual(目标.read_text(encoding="utf-8"), "甲\n3\n")
        self.assertFalse(文本文件.保存列表到文本(目标, ["已写入暂存区", "\ud800"]))
        self.assertEqual(目标.read_bytes(), 原字节)
        self.assertTrue(文本文件.保存列表到文本(目标, []))
        self.assertEqual(目标.read_bytes(), b"")
        self.assertEqual(list(目标.parent.iterdir()), [目标])

    def test_文本尾行兼容所有换行(self):
        路径 = self.路径 / "文本"
        self.assertIsNone(文本文件.取文件最后一行(路径))
        for 内容 in ("", "\n", "甲\r\n 乙 \r丙", "甲\n尾\n\n", "无结尾换行"):
            路径.write_bytes(内容.encode())
            with self.subTest(内容=内容):
                行 = 内容.splitlines()
                self.assertEqual(文本文件.取文件最后一行(路径), 行[-1] if 行 else None)
                for 数量 in (-1, 0, 1, 2, 10 ** 30):
                    self.assertEqual(文本文件.取文件后N行(路径, 数量), 行[-数量:] if 数量 > 0 else [])
        路径.write_bytes(b"\xff")
        self.assertIsNone(文本文件.取文件最后一行(路径))
        self.assertEqual(文本文件.取文件后N行(路径, 1), [])

    def test_SHA256摘要(self):
        路径 = self.路径 / "测试.bin"
        self.assertIsNone(文件.计算文件SHA256(路径))
        for 内容 in (b"", b"abc", bytes(range(256)) * 9000):
            路径.write_bytes(内容)
            self.assertEqual(文件.计算文件SHA256(路径), hashlib.sha256(内容).hexdigest())

    @unittest.skipUnless(os.name == "nt", "Windows 桌面查询")
    def test_重定向桌面优先查询与回退(self):
        模块 = importlib.import_module("zfx.目录.取系统桌面目录")
        默认 = self.路径 / "Desktop"
        重定向 = self.路径 / "重定向桌面"
        默认.mkdir()
        重定向.mkdir()
        with patch.dict(os.environ, {"USERPROFILE": str(self.路径)}):
            with patch.object(模块, "_Windows桌面", return_value=重定向):
                self.assertEqual(目录.取系统桌面目录(), str(重定向))
            with patch.object(模块, "_Windows桌面", return_value=self.路径 / "不存在"):
                self.assertEqual(目录.取系统桌面目录(), str(默认))
            with patch.object(模块, "_Windows桌面", return_value=None):
                self.assertEqual(目录.取系统桌面目录(), str(默认))


class 线程回归(unittest.TestCase):
    def test_并发受限且返回按输入排序(self):
        互斥 = threading.Lock()
        已开始 = threading.Barrier(2, timeout=5)
        计数 = 0
        最高 = 0
        def 任务(序号):
            nonlocal 计数, 最高
            with 互斥:
                计数 += 1
                最高 = max(计数, 最高)
            if 序号 < 2:
                已开始.wait()
            with 互斥:
                计数 -= 1
            return 序号 ** 2

        self.assertEqual(多线程.限并发执行任务(任务, ((i,) for i in range(6)), 2),
                         [0, 1, 4, 9, 16, 25])
        self.assertEqual(最高, 2)
        self.assertEqual(多线程.限并发执行任务(len, ["abc", "d"]), [3, 1])
        self.assertEqual(多线程.限并发执行任务(pow, []), [])

    def test_任务异常会归还给调用者(self):
        def 失败(元素):
            raise LookupError("失败")
        def 输入():
            yield 1
            self.fail("最大并发数为一时，失败后应停止领取")
        with self.assertRaisesRegex(LookupError, "失败"):
            多线程.限并发执行任务(失败, 输入(), 1)
        for 无效 in (False, 0, -1, 1.5):
            with self.assertRaises(ValueError):
                多线程.限并发执行任务(失败, [], 无效)
        with self.assertRaises(TypeError):
            多线程.限并发执行任务(None, [])

    def test_批量超时后线程仍可运行(self):
        停止 = threading.Event()
        线程 = threading.Thread(target=停止.wait)
        线程.start()
        try:
            self.assertIsNone(多线程.等待线程结束_批量([线程], 超时时间=0))
            self.assertTrue(线程.is_alive())
        finally:
            停止.set()
            线程.join()


if __name__ == "__main__":
    unittest.main()
