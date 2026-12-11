"""验证 MySQL 参数绑定、事务边界和失败后的连接状态。"""

import unittest
from unittest.mock import MagicMock, patch

from pymysql.cursors import DictCursor
from pymysql.err import IntegrityError, OperationalError

from zfx import mysqlx


class MySQL行为测试(unittest.TestCase):
    def setUp(self):
        self.连接 = MagicMock(client_flag=0)
        self.连接.server_status = 2
        self.连接.get_autocommit.return_value = True
        self.游标 = self.连接.cursor.return_value.__enter__.return_value
        self.游标.executemany.side_effect = lambda sql, rows: len(rows)

    def test_连接参数及原始拒绝原因(self):
        with patch("pymysql.connect") as 连接器:
            实际 = mysqlx.连接数据库("localhost", "app", "示例密码", "books", 端口=3310, 读超时秒=9)
            self.assertIs(实际, 连接器.return_value)
            self.assertEqual(连接器.call_args.kwargs["port"], 3310)
            self.assertEqual(连接器.call_args.kwargs["read_timeout"], 9)
            self.assertTrue(连接器.call_args.kwargs["autocommit"])
            原因 = OperationalError(1045, "拒绝")
            连接器.side_effect = 原因
            with self.assertRaises(OperationalError) as 捕获:
                mysqlx.连接数据库("localhost", "app", "", "books")
            self.assertIs(捕获.exception, 原因)

    def test_断线检查不会重新登录(self):
        self.连接.ping.side_effect = OperationalError(2013, "丢失")
        self.assertFalse(mysqlx.检查连接(self.连接))
        self.连接.ping.assert_called_once_with(reconnect=False)
        self.连接.open = False
        self.assertFalse(mysqlx.检查连接(self.连接))
        self.assertEqual(self.连接.ping.call_count, 1)
        mysqlx.关闭连接(self.连接)
        self.连接.close.assert_not_called()

    def test_查询区分无结果及驱动异常(self):
        sql, 值 = "SELECT name FROM users WHERE id=%s", ("a'b",)
        self.游标.fetchall.return_value = ()
        self.assertEqual(mysqlx.查询全部(self.连接, sql, 值), [])
        self.连接.cursor.assert_called_once_with(DictCursor)
        self.游标.execute.assert_called_once_with(sql, 值)
        self.游标.fetchone.return_value = {"name": None}
        self.assertEqual(mysqlx.查询一条(self.连接, sql, 值), {"name": None})
        self.游标.fetchone.return_value = None
        self.assertIsNone(mysqlx.查询一条(self.连接, sql, 值))
        self.游标.execute.side_effect = OperationalError(2006, "断线")
        with self.assertRaises(OperationalError):
            mysqlx.查询全部(self.连接, sql, 值)

    def test_写入接口提前拒绝隐式提交和多语句连接(self):
        from pymysql.constants.CLIENT import MULTI_STATEMENTS
        for 执行 in [
            lambda sql: mysqlx.执行写入(self.连接, sql),
            lambda sql: mysqlx.批量写入(self.连接, sql, [(1,)]),
        ]:
            self.连接.client_flag = 0
            for sql in ["TRUNCATE TABLE books", "ALTER TABLE books ADD x INT", "COMMIT", "SET autocommit=1"]:
                with self.assertRaisesRegex(ValueError, "DML"):
                    执行(sql)
            self.连接.client_flag = MULTI_STATEMENTS
            with self.assertRaisesRegex(ValueError, "MULTI_STATEMENTS"):
                执行("UPDATE books SET x=1; COMMIT")
        self.游标.execute.assert_not_called()
        self.游标.executemany.assert_not_called()
        self.连接.begin.assert_not_called()

    def test_合法值或单条SQL文本中的分号不被误判(self):
        self.游标.rowcount = 1
        sql = "UPDATE books SET note='a;b' WHERE title=%s"
        self.assertEqual(mysqlx.执行写入(self.连接, sql, ("春;日",)), 1)
        self.游标.execute.assert_called_once_with(sql, ("春;日",))

    def test_单条写入不擅自提交(self):
        self.游标.rowcount = 0
        self.assertEqual(mysqlx.执行写入(self.连接, "UPDATE books SET stock=%s", (2,)), 0)
        self.连接.commit.assert_not_called()
        self.连接.rollback.assert_not_called()

    def test_两条写入组成同一事务(self):
        with mysqlx.事务(self.连接) as 会话:
            self.assertIs(会话, self.连接)
            mysqlx.执行写入(会话, "UPDATE a SET x=1")
            mysqlx.执行写入(会话, "UPDATE b SET y=1")
            self.连接.commit.assert_not_called()
        self.连接.begin.assert_called_once_with()
        self.连接.commit.assert_called_once_with()
        self.连接.rollback.assert_not_called()

    def test_业务异常必须回滚(self):
        原因 = ValueError("待复核")
        with self.assertRaises(ValueError) as 捕获:
            with mysqlx.事务(self.连接):
                raise 原因
        self.assertIs(捕获.exception, 原因)
        self.连接.rollback.assert_called_once_with()
        self.连接.commit.assert_not_called()

    def test_提交确认丢失不补发(self):
        原因 = OperationalError(2013, "未收到提交确认")
        self.连接.commit.side_effect = 原因
        with self.assertRaises(OperationalError) as 捕获:
            mysqlx.插入记录(self.连接, "orders", {"编号": 1})
        self.assertIs(捕获.exception, 原因)
        self.assertEqual(self.游标.executemany.call_count, 1)
        self.连接.commit.assert_called_once_with()
        self.连接.close.assert_called_once_with()
        self.连接.rollback.assert_not_called()

    def test_回滚失败保留原始错误和清理错误(self):
        原因 = ValueError("输入失败")
        清理错误 = OperationalError(2006, "网络断开")
        self.连接.rollback.side_effect = 清理错误
        with self.assertRaises(ValueError) as 捕获:
            with mysqlx.事务(self.连接):
                raise 原因
        self.assertIs(捕获.exception, 原因)
        self.assertIs(捕获.exception.__cause__, 清理错误)
        self.连接.close.assert_called_once_with()

    def test_嵌套事务仅回滚内层(self):
        with mysqlx.事务(self.连接):
            with self.assertRaises(ValueError):
                with mysqlx.事务(self.连接):
                    raise ValueError()
            self.连接.rollback.assert_not_called()
            self.连接.commit.assert_not_called()
        指令 = [调用.args[0] for 调用 in self.游标.execute.call_args_list]
        标记 = 指令[0].split()[1]
        self.assertEqual(指令, ["SAVEPOINT "+标记, "ROLLBACK TO SAVEPOINT "+标记, "RELEASE SAVEPOINT "+标记])
        self.assertNotIn("_zfx_mysql_事务", vars(self.连接))
        self.连接.commit.assert_called_once_with()

    def test_拒绝混入外部事务(self):
        for 自动, 状态 in [(False, 0), (True, 3)]:
            with self.subTest(自动=自动, 状态=状态):
                self.连接.get_autocommit.return_value = 自动
                self.连接.server_status = 状态
                with self.assertRaises(ValueError):
                    with mysqlx.事务(self.连接):
                        self.fail("不应进入")
        self.连接.begin.assert_not_called()

    def test_流式批量输入不会预读所有行(self):
        批次长度 = []
        def 数据():
            for i in range(5):
                if i == 2:
                    self.assertEqual(批次长度, [2])
                yield (i,)
        def 写入(sql, rows):
            批次长度.append(len(rows))
            return len(rows)
        self.游标.executemany.side_effect = 写入
        self.assertEqual(mysqlx.批量写入(self.连接, "INSERT ...", 数据(), 每批条数=2), 5)
        self.assertEqual(批次长度, [2, 2, 1])
        self.连接.commit.assert_called_once_with()

    def test_空批量及无效批量上限(self):
        self.assertEqual(mysqlx.批量写入(self.连接, "INSERT ...", iter(())), 0)
        self.assertEqual(mysqlx.批量插入记录(self.连接, "books", []), 0)
        for 值 in [0, -1, True, 1.5]:
            with self.assertRaises(ValueError):
                mysqlx.批量写入(self.连接, "INSERT ...", [], 每批条数=值)
        self.连接.begin.assert_not_called()

    def test_输入生成中途报错回滚前一批(self):
        def 数据():
            yield (1,)
            raise RuntimeError("读文件失败")
        with self.assertRaisesRegex(RuntimeError, "读文件"):
            mysqlx.批量写入(self.连接, "INSERT ...", 数据(), 每批条数=1)
        self.assertEqual(self.游标.executemany.call_count, 1)
        self.连接.rollback.assert_called_once_with()
        self.连接.commit.assert_not_called()

    def test_不同字段顺序和带引号的值(self):
        记录 = [{"uid": 1, "名": "A'B"}, {"名": "C", "uid": 2}]
        self.assertEqual(mysqlx.批量插入记录(self.连接, "users", 记录), 2)
        self.游标.executemany.assert_called_once_with(
            "INSERT INTO `users` (`uid`, `名`) VALUES (%s, %s)", [(1,"A'B"), (2,"C")])
        self.assertEqual(mysqlx.引用标识符("order"), "`order`")
        for 名称 in ["", "x.y", "a`b", "a b", "a"*65]:
            with self.assertRaises(ValueError):
                mysqlx.引用标识符(名称)
        with self.assertRaises(TypeError):
            mysqlx.引用标识符(None)

    def test_各行字段不完整会整批回滚(self):
        with self.assertRaisesRegex(ValueError, "第 2 条"):
            mysqlx.批量插入记录(self.连接, "users", [{"uid": 1}, {"bad": 2}], 每批条数=1)
        self.连接.rollback.assert_called_once_with()
        self.连接.commit.assert_not_called()

    def test_去重只忽略唯一键冲突(self):
        重复 = IntegrityError(1062, "重复")
        self.游标.execute.side_effect = [1, 重复, 1]
        记录 = [{"id": i} for i in [1,1,2]]
        self.assertEqual(mysqlx.批量插入记录(self.连接, "books", 记录, 跳过重复=True), 2)
        外键错误 = IntegrityError(1452, "外键错误")
        self.游标.execute.side_effect = [1, 外键错误]
        with self.assertRaises(IntegrityError) as 捕获:
            mysqlx.批量插入记录(self.连接, "books", 记录, 跳过重复=True)
        self.assertIs(捕获.exception, 外键错误)
        self.连接.rollback.assert_called_once_with()

    def test_默认重复会失败(self):
        self.游标.executemany.side_effect = IntegrityError(1062, "重复")
        with self.assertRaises(IntegrityError):
            mysqlx.插入记录(self.连接, "books", {"id": 4})
        self.连接.rollback.assert_called_once_with()
        with self.assertRaises(TypeError):
            mysqlx.插入记录(self.连接, "books", {"id": 4}, 跳过重复="否")

    def test_只列出当前数据库的表(self):
        self.游标.fetchall.return_value = [("books",), ("users",)]
        self.assertEqual(mysqlx.列出数据表(self.连接), ["books", "users"])
        self.assertIn("DATABASE()", self.游标.execute.call_args.args[0])
        self.assertIn("BASE TABLE", self.游标.execute.call_args.args[0])
