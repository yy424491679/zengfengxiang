"""核对经典 MySQL 分类的全部调用签名和典型返回约定。"""

import inspect
import json
import unittest
from datetime import date
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, call, patch

import zfx.mysql as mysql
import zfx.mysqlx as mysqlx


# 2.0.157 发布包的参数顺序、关键字限制和默认值。
经典签名 = {
    "删除记录": "(连接对象, 表名, 条件)",
    "增加_单条记录": "(连接对象, 表名, 数据字典)",
    "执行SQL_写入": "(连接对象, SQL, 参数=None, *, 失败回滚=True)",
    "执行SQL_单行": "(连接对象, SQL, 参数=None)",
    "执行SQL_查询": "(连接对象, SQL, 参数=None)",
    "数据库连接_是否活跃": "(连接对象)",
    "断开数据库连接": "(连接对象)",
    "更新_SQL语句条件": "(连接对象, 表名, 值字典, 条件)",
    "更新_指定字段空值填充": "(连接对象, 表名, 字段名, 填充数据)",
    "更新_清空字段数据": "(连接对象, 表名, 字段名, *, 置为NULL=False)",
    "更新_清空数据表": "(连接对象, 表名)",
    "更新_置字段所有数据为Null": "(连接对象, 表名, 字段名)",
    "更新_追加内容": "(连接对象, 表名, 字段名, 新内容, 条件)",
    "查询_保存表数据到文本": "(连接对象, 表名, 字段列表=None, 保存路径=None, *, 编码='utf-8')",
    "查询_取所有表名": "(连接对象)",
    "查询_唯一值数量": "(连接对象, 表名, 字段名)",
    "查询_字段值_按时间排序": "(连接对象, 表名, 目标字段, 时间字段, *, 限制条数=None, 是否最新优先=True)",
    "查询_字段值_条件为NULL": "(连接对象, 表名, 目标字段, 条件字段)",
    "查询_字段全部值": "(连接对象, 表名, 字段名)",
    "查询_字段全部值_按ID排序": "(连接对象, 表名, 字段名, *, 是否倒序=False)",
    "查询_字段全部值_按字段排序": "(连接对象, 表名, 目标字段, 排序字段, 是否倒序=False)",
    "查询_最后一条记录": "(连接对象, 表名)",
    "查询_条件查找": "(连接对象, 表名, 条件)",
    "查询_第一条记录": "(连接对象, 表名)",
    "查询_获取列名": "(连接对象, 表名)",
    "查询_表结构": "(连接对象, 表名)",
    "查询_表记录总数": "(连接对象, 表名)",
    "查询_随机取出一条记录": "(连接对象, 表名)",
    "连接数据库": "(主机, 用户名, 密码, 数据库名, 字符集='utf8mb4', 端口=3306, *, 自动提交=True, 连接超时秒=10, 读超时秒=30, 写超时秒=30)",
}


class 经典契约测试(unittest.TestCase):
    def test_全部二十九个公开函数及其签名(self):
        导出 = {名: 函数 for 名, 函数 in vars(mysql).items()
              if not 名.startswith("_") and inspect.isfunction(函数)}
        self.assertEqual(set(导出), set(经典签名))
        self.assertEqual(len(导出), 29)
        for 名, 函数 in 导出.items():
            with self.subTest(函数=名):
                self.assertIs(函数, getattr(import_module("zfx.mysql." + 名), 名))
                签名 = inspect.signature(函数)
                参数 = [项.replace(annotation=inspect.Signature.empty) for 项 in 签名.parameters.values()]
                简化 = 签名.replace(parameters=参数, return_annotation=inspect.Signature.empty)
                self.assertEqual(str(简化), 经典签名[名])

    def test_新旧分类可以共存(self):
        self.assertIsNot(mysql.连接数据库, mysqlx.连接数据库)
        self.assertEqual(mysql.连接数据库.__module__, "zfx.mysql.连接数据库")
        self.assertTrue(hasattr(mysqlx, "批量插入记录"))
        self.assertFalse(hasattr(mysql, "批量插入记录"))
        self.assertFalse(hasattr(mysqlx, "执行SQL_写入"))

    def test_连接仍支持旧位置参数且失败返回空(self):
        with patch("pymysql.connect") as 驱动:
            结果 = mysql.连接数据库("localhost", "app", "示例", "books", "utf8mb4", 3310, 自动提交=False)
            self.assertIs(结果, 驱动.return_value)
            self.assertEqual(驱动.call_args.kwargs["port"], 3310)
            self.assertIs(驱动.call_args.kwargs["autocommit"], False)
            驱动.side_effect = OSError("模拟连接中断")
            self.assertIsNone(mysql.连接数据库("localhost", "app", "示例", "books"))

    def test_写入按条提交且失败返回布尔(self):
        连接 = MagicMock()
        游标 = 连接.cursor.return_value.__enter__.return_value
        SQL = "UPDATE books SET title=%s WHERE id=%s"
        self.assertIs(mysql.执行SQL_写入(连接, SQL, ["示例", 1]), True)
        游标.execute.assert_called_once_with(SQL, ("示例", 1))
        连接.commit.assert_called_once_with()
        游标.execute.side_effect = OSError("模拟写入失败")
        self.assertIs(mysql.执行SQL_写入(连接, SQL), False)
        连接.rollback.assert_called_once_with()
        self.assertIs(mysql.执行SQL_写入(连接, SQL, 失败回滚=False), False)
        self.assertEqual(连接.rollback.call_count, 1)

    def test_保留多行单行及错误返回约定(self):
        连接 = MagicMock()
        游标 = 连接.cursor.return_value.__enter__.return_value
        游标.fetchall.return_value = ((1, "示例"),)
        游标.fetchone.return_value = (1, "示例")
        self.assertEqual(mysql.执行SQL_查询(连接, "SELECT id,title FROM books"), ((1,"示例"),))
        self.assertEqual(mysql.执行SQL_单行(连接, "SELECT id,title FROM books LIMIT 1"), (1,"示例"))
        游标.execute.side_effect = OSError("模拟查询失败")
        self.assertEqual(mysql.执行SQL_查询(连接, "SELECT id FROM books"), [])
        self.assertIsNone(mysql.执行SQL_单行(连接, "SELECT id FROM books LIMIT 1"))
        self.assertIsNone(mysql.查询_表记录总数(连接, "books"))
        self.assertFalse(mysql.数据库连接_是否活跃(None))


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
        self.assertIs(mysql.查询_保存表数据到文本(self.连接, "game", self.路径), True)
        self.游标.execute.assert_called_once_with("SELECT * FROM `game`")
        self.assertEqual(self.游标.fetchmany.call_args_list, [call(1000)] * 3)
        self.游标.fetchall.assert_not_called()
        self.assertEqual([json.loads(行) for 行 in self.路径.read_text("utf-8").splitlines()],
                         [{"编号": 5, "备注": 值}, {"编号": 7, "备注": "2025-12-01"}])

    def test_字段列表与空结果(self):
        self.游标.description = [("name",), ("id",)]
        self.游标.fetchmany.return_value = []
        self.路径.write_bytes(b"old")
        self.assertIs(mysql.查询_保存表数据到文本(self.连接, "game", ["name", "id"], self.路径), True)
        self.游标.execute.assert_called_once_with("SELECT `name`, `id` FROM `game`")
        self.assertEqual(self.路径.read_bytes(), b"")
        self.assertIs(mysql.查询_保存表数据到文本(self.连接, "bad name", self.路径), False)

    def test_中断或编码失败保留旧文件(self):
        self.路径.write_bytes(b"old")
        self.游标.description = [("name",)]
        self.游标.fetchmany.side_effect = [[("first",)], OSError("模拟数据库断开")]
        self.assertIs(mysql.查询_保存表数据到文本(self.连接, "game", self.路径), False)
        self.游标.fetchmany.side_effect = [[("中文",)], []]
        self.assertIs(mysql.查询_保存表数据到文本(self.连接, "game", self.路径, 编码="ascii"), False)
        self.assertEqual(self.路径.read_bytes(), b"old")
        self.assertEqual(list(self.目录.iterdir()), [self.路径])
