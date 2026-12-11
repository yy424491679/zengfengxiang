"""使用临时目录和模拟服务验证网络、数据库和邮件接口。"""

import io
import json
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, Mock, call, patch

from zfx import http, mysqlx, 网页协议, 邮件IMAP, 邮件POP3


class 图片下载测试(unittest.TestCase):
    def setUp(self):
        临时目录 = TemporaryDirectory()
        self.addCleanup(临时目录.cleanup)
        self.目录 = Path(临时目录.name)
        self.目标 = self.目录 / "图片"
        self.响应 = MagicMock()
        self.响应.__enter__.return_value = self.响应
        self.响应.status_code = 200
        模拟 = patch("requests.get", return_value=self.响应)
        self.请求 = 模拟.start()
        self.addCleanup(模拟.stop)
        self.网址 = "https://example.invalid/image"

    def test_两套入口各自的状态码和返回值(self):
        self.响应.status_code = 201
        self.响应.iter_content.return_value = [b"", b"test"]
        self.assertEqual(http.图片下载(self.网址, 保存路径=str(self.目标)), str(self.目标))
        self.assertEqual(self.目标.read_bytes(), b"test")
        self.assertIs(网页协议.图片下载(self.网址, self.目录, "图片"), False)
        self.assertEqual(self.目标.read_bytes(), b"test")
        self.响应.status_code = 200
        self.响应.raw = io.BytesIO(b"")
        self.assertIs(网页协议.图片下载(self.网址, self.目录, "图片"), True)
        self.assertEqual(self.目标.read_bytes(), b"")
        self.目标.write_bytes(b"old")
        self.响应.status_code = 204
        self.响应.iter_content.return_value = []
        self.assertIsNone(http.图片下载(self.网址, str(self.目标)))
        self.assertEqual(self.目标.read_bytes(), b"old")
        self.assertEqual(list(self.目录.iterdir()), [self.目标])

    def test_写到一半断线保留旧文件并清理临时文件(self):
        def 中断的数据():
            yield b"partial"
            raise OSError("模拟读取中断")

        self.目标.write_bytes(b"original")
        self.响应.iter_content.return_value = 中断的数据()
        self.响应.raw.read.side_effect = [b"partial", OSError("模拟读取中断")]
        self.assertIsNone(http.图片下载(self.网址, str(self.目标)))
        self.assertIs(网页协议.图片下载(self.网址, self.目录, "图片"), False)
        self.assertEqual(self.目标.read_bytes(), b"original")
        self.assertEqual(list(self.目录.iterdir()), [self.目标])
        self.目标.unlink()
        self.响应.iter_content.return_value = 中断的数据()
        self.assertIsNone(http.图片下载(self.网址, str(self.目标)))
        self.assertEqual(list(self.目录.iterdir()), [])
        self.assertEqual(self.响应.__exit__.call_count, 3)

    def test_不覆盖选项保护并发完成的文件(self):
        def 同时完成():
            self.目标.write_bytes(b"first")
            yield b"second"

        self.响应.iter_content.return_value = 同时完成()
        self.assertEqual(http.图片下载(self.网址, str(self.目标), 覆盖=False), str(self.目标))
        self.assertEqual(self.目标.read_bytes(), b"first")
        self.assertEqual(http.图片下载(self.网址, str(self.目标), 覆盖=False), str(self.目标))
        self.请求.assert_called_once()
        self.assertEqual(list(self.目录.iterdir()), [self.目标])

    def test_从网址取文件名并保持请求选项(self):
        self.响应.iter_content.return_value = [b"abc"]
        网址 = "https://example.invalid/a%20b.png?v=1"
        self.assertEqual(
            http.图片下载(网址, 保存目录=str(self.目录), headers={"X-Test": "1"},
                      cookies={"test": "1"}, timeout=2, verify=False, proxies={}, chunk_size=16, 覆盖=False),
            str(self.目录 / "a b.png"),
        )
        self.响应.iter_content.assert_called_once_with(chunk_size=16)
        self.请求.assert_called_once_with(url=网址, headers={"X-Test": "1"}, cookies={"test": "1"},
                                       timeout=2, verify=False, proxies={}, stream=True, allow_redirects=True)


class 数据导出测试(unittest.TestCase):
    def setUp(self):
        临时目录 = TemporaryDirectory()
        self.addCleanup(临时目录.cleanup)
        self.目录 = Path(临时目录.name)
        self.路径 = self.目录 / "数据.jsonl"
        self.连接 = MagicMock()
        self.游标 = self.连接.cursor.return_value.__enter__.return_value

    def test_普通和字典游标多批导出_旧位置参数(self):
        self.游标.description = [("编号",), ("备注",)]
        值 = "逗号、引号\"和\n换行"
        self.游标.fetchmany.side_effect = [[(5, 值)], [{"备注": date(2025, 12, 1), "编号": 7}], []]
        self.assertIs(mysqlx.查询_保存表数据到文本(self.连接, "game", self.路径), True)
        self.游标.execute.assert_called_once_with("SELECT * FROM `game`")
        self.assertEqual(self.游标.fetchmany.call_args_list, [call(1000)] * 3)
        self.游标.fetchall.assert_not_called()
        self.assertEqual([json.loads(行) for 行 in self.路径.read_text("utf-8").splitlines()],
                         [{"编号": 5, "备注": 值}, {"编号": 7, "备注": "2025-12-01"}])

    def test_字段列表与空结果(self):
        self.游标.description = [("name",), ("id",)]
        self.游标.fetchmany.return_value = []
        self.路径.write_bytes(b"old")
        self.assertIs(mysqlx.查询_保存表数据到文本(self.连接, "game", ["name", "id"], self.路径), True)
        self.游标.execute.assert_called_once_with("SELECT `name`, `id` FROM `game`")
        self.assertEqual(self.路径.read_bytes(), b"")
        self.assertIs(mysqlx.查询_保存表数据到文本(self.连接, "bad name", self.路径), False)

    def test_中断或编码失败保留旧文件(self):
        self.路径.write_bytes(b"old")
        self.游标.description = [("name",)]
        self.游标.fetchmany.side_effect = [[("first",)], OSError("模拟数据库断开")]
        self.assertIs(mysqlx.查询_保存表数据到文本(self.连接, "game", self.路径), False)
        self.游标.fetchmany.side_effect = [[("中文",)], []]
        self.assertIs(mysqlx.查询_保存表数据到文本(self.连接, "game", self.路径, 编码="ascii"), False)
        self.assertEqual(self.路径.read_bytes(), b"old")
        self.assertEqual(list(self.目录.iterdir()), [self.路径])


class 邮件测试(unittest.TestCase):
    def test_IMAP_标记被拒绝不执行清除(self):
        连接 = Mock()
        连接.store.side_effect = [("OK", []), ("NO", [])]
        self.assertIs(邮件IMAP.删除邮件(连接, [b"2", b"4", b"7"]), False)
        self.assertEqual(连接.store.call_args_list, [call(b"2", "+FLAGS", "\\Deleted"),
                                                call(b"4", "+FLAGS", "\\Deleted")])
        连接.expunge.assert_not_called()

    def test_IMAP_清除回复及空输入(self):
        连接 = Mock()
        self.assertIs(邮件IMAP.删除邮件(连接, iter([])), True)
        连接.expunge.assert_not_called()
        连接.store.return_value = (b"OK", [])
        连接.expunge.return_value = ("NO", [])
        self.assertIs(邮件IMAP.删除邮件(连接, [b"2"]), False)
        连接.expunge.return_value = (b"OK", [])
        self.assertIs(邮件IMAP.删除邮件(连接, [b"2"]), True)

    def test_POP3_按现存编号倒序读取并保留邮件原文(self):
        连接 = Mock()
        连接.list.return_value = (b"+OK", [b"2 40", b"9 80", b"5 70"], 0)
        连接.retr.side_effect = lambda 编号: (b"+OK", [str(编号).encode(), b"", b"body"], 0)
        self.assertEqual(邮件POP3.获取最新N封邮件(连接, 2), [b"9\r\n\r\nbody", b"5\r\n\r\nbody"])
        self.assertEqual(连接.retr.call_args_list, [call(9), call(5)])

    def test_POP3_原有固定封数接口仍保留返回格式(self):
        连接 = Mock()
        连接.stat.return_value = (2, 30)
        连接.retr.side_effect = lambda 编号: (b"+OK", [str(编号).encode()], 0)
        self.assertEqual(邮件POP3.获取最新一封邮件(连接), b"2")
        self.assertEqual(邮件POP3.获取最新五封邮件(连接), [b"2", b"1"])
        self.assertEqual(邮件POP3.获取最新十封邮件(连接), [b"2", b"1"])
        连接.stat.return_value = (0, 0)
        for 读取 in (邮件POP3.获取最新一封邮件, 邮件POP3.获取最新五封邮件, 邮件POP3.获取最新十封邮件):
            self.assertIs(读取(连接), False)

    def test_POP3_空邮箱无效数量与中断(self):
        连接 = Mock()
        for 数量 in (False, True, 0, -1, 2.5, "2", None):
            self.assertEqual(邮件POP3.获取最新N封邮件(连接, 数量), [])
        连接.list.assert_not_called()
        连接.list.return_value = (b"+OK", [], 0)
        self.assertEqual(邮件POP3.获取最新N封邮件(连接, 99), [])
        连接.list.return_value = (b"+OK", [b"1 20", b"2 20"], 0)
        连接.retr.side_effect = [(b"+OK", [b"second"], 0), OSError("模拟连接中断")]
        self.assertEqual(邮件POP3.获取最新N封邮件(连接, 99), [b"second"])
        连接.list.side_effect = OSError("模拟连接中断")
        self.assertEqual(邮件POP3.获取最新N封邮件(连接, 99), [])
        连接.quit.assert_not_called()


if __name__ == "__main__":
    unittest.main()
