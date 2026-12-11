"""使用临时目录和模拟服务验证网络、数据库和邮件接口。"""

import json
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, Mock, call

from zfx import mysqlx, 邮件IMAP, 邮件POP3


class 数据导出测试(unittest.TestCase):
    def setUp(self):
        临时目录 = TemporaryDirectory()
        self.addCleanup(临时目录.cleanup)
        self.目录 = Path(临时目录.name)
        self.路径 = self.目录 / "数据.jsonl"
        self.连接 = MagicMock()
        self.游标 = self.连接.cursor.return_value.__enter__.return_value

    def test_普通和字典游标多批导出(self):
        self.游标.description = [("编号",), ("备注",)]
        值 = "逗号、引号\"和\n换行"
        self.游标.fetchmany.side_effect = [[(5, 值)], [{"备注": date(2025, 12, 1), "编号": 7}], []]
        self.assertEqual(mysqlx.导出表到文本(self.连接, "game", self.路径), 2)
        self.游标.execute.assert_called_once_with("SELECT * FROM `game`")
        self.assertEqual(self.游标.fetchmany.call_args_list, [call(1000)] * 3)
        self.游标.fetchall.assert_not_called()
        self.assertEqual([json.loads(行) for 行 in self.路径.read_text("utf-8").splitlines()],
                         [{"编号": 5, "备注": 值}, {"编号": 7, "备注": "2025-12-01"}])

    def test_字段列表与空结果(self):
        self.游标.description = [("name",), ("id",)]
        self.游标.fetchmany.return_value = []
        self.路径.write_bytes(b"old")
        self.assertEqual(mysqlx.导出表到文本(self.连接, "game", self.路径, 字段=["name", "id"]), 0)
        self.游标.execute.assert_called_once_with("SELECT `name`, `id` FROM `game`")
        self.assertEqual(self.路径.read_bytes(), b"")
        with self.assertRaises(ValueError):
            mysqlx.导出表到文本(self.连接, "bad name", self.路径)

    def test_中断或编码失败保留旧文件(self):
        self.路径.write_bytes(b"old")
        self.游标.description = [("name",)]
        self.游标.fetchmany.side_effect = [[("first",)], OSError("模拟数据库断开")]
        with self.assertRaises(OSError):
            mysqlx.导出表到文本(self.连接, "game", self.路径)
        self.游标.fetchmany.side_effect = [[("中文",)], []]
        with self.assertRaises(UnicodeEncodeError):
            mysqlx.导出表到文本(self.连接, "game", self.路径, 编码="ascii")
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
