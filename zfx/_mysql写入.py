"""MySQL 写入会话的内部实现，统一管理驱动连接、保存点及批次。"""

import re
from collections.abc import Iterable, Iterator, Mapping
from contextlib import contextmanager, suppress
from itertools import chain, islice
from uuid import uuid4

from pymysql.connections import Connection
from pymysql.constants.CLIENT import MULTI_STATEMENTS
from pymysql.constants.SERVER_STATUS import SERVER_STATUS_IN_TRANS
from pymysql.err import IntegrityError


class _写入会话:
    """包装调用方提供的连接，不重新连接，不重试提交。"""

    def __init__(self, 连接: Connection):
        self.连接 = 连接

    @contextmanager
    def 事务范围(self) -> Iterator[Connection]:
        """顶层管理完整事务，内层管理保存点。"""
        连接 = self.连接
        已托管 = vars(连接).get("_zfx_mysql_事务") is True
        if 已托管:
            保存点 = "zfx_" + uuid4().hex
            with 连接.cursor() as 游标:
                游标.execute("SAVEPOINT " + 保存点)
            try:
                yield 连接
            except BaseException as 原因:
                try:
                    with 连接.cursor() as 游标:
                        游标.execute("ROLLBACK TO SAVEPOINT " + 保存点)
                        游标.execute("RELEASE SAVEPOINT " + 保存点)
                except BaseException as 清理错误:
                    with suppress(Exception):
                        连接.close()
                    raise 原因 from 清理错误
                raise
            else:
                with 连接.cursor() as 游标:
                    游标.execute("RELEASE SAVEPOINT " + 保存点)
            return

        if not 连接.get_autocommit() or 连接.server_status & SERVER_STATUS_IN_TRANS:
            raise ValueError("请使用开启自动提交、尚未进入外部事务的连接")
        连接.begin()
        连接._zfx_mysql_事务 = True
        try:
            yield 连接
        except BaseException as 原因:
            try:
                连接.rollback()
            except BaseException as 清理错误:
                with suppress(Exception):
                    连接.close()
                raise 原因 from 清理错误
            raise
        else:
            try:
                连接.commit()
            except BaseException:
                with suppress(Exception):
                    连接.close()
                raise
        finally:
            del 连接._zfx_mysql_事务

    @staticmethod
    def 安全名称(名称: str) -> str:
        """引用一个经过校验的表名或字段名。"""
        if not isinstance(名称, str):
            raise TypeError("表名或字段名必须是字符串")
        if not re.fullmatch(r"\w{1,64}", 名称) or any(ord(字符) > 0xFFFF for 字符 in 名称):
            raise ValueError("表名或字段名只允许 1 至 64 个汉字、字母、数字或下划线")
        return f"`{名称}`"

    def 检查写入语句(self, SQL: str) -> None:
        """拒绝隐式提交命令及允许多语句的连接。"""
        if not isinstance(SQL, str):
            raise TypeError("SQL 应为字符串")
        if not re.match(r"\s*(?:INSERT|UPDATE|DELETE|REPLACE)\b", SQL, flags=re.IGNORECASE | re.ASCII):
            raise ValueError("写入 SQL 只支持以 INSERT、UPDATE、DELETE 或 REPLACE 开头的 DML 语句")
        if self.连接.client_flag & MULTI_STATEMENTS:
            raise ValueError("写入连接必须禁用 MULTI_STATEMENTS，一次只能执行一条语句")

    def 分批执行(self, SQL: str, 参数序列, 每批条数: int) -> int:
        """在一个事务内逐批写入，迭代失败也回滚已执行的批次。"""
        self.检查写入语句(SQL)
        if type(每批条数) is not int or 每批条数 < 1:
            raise ValueError("每批条数必须是正整数")
        输入 = iter(参数序列)
        批次 = list(islice(输入, 每批条数))
        if not 批次:
            return 0
        影响行数 = 0
        with self.事务范围():
            with self.连接.cursor() as 游标:
                while 批次:
                    影响行数 += 游标.executemany(SQL, 批次)
                    del 批次
                    批次 = list(islice(输入, 每批条数))
        return 影响行数

    def 插入字段行(self, 表名: str, 记录序列: Iterable[Mapping], 每批条数: int, 跳过重复: bool) -> int:
        """由首行确定字段顺序；跳过重复时只收下 MySQL 1062。"""
        表 = self.安全名称(表名)
        if type(每批条数) is not int or 每批条数 < 1:
            raise ValueError("每批条数必须是正整数")
        if type(跳过重复) is not bool:
            raise TypeError("跳过重复必须是布尔值")
        输入 = iter(记录序列)
        try:
            首条 = next(输入)
        except StopIteration:
            return 0
        if not isinstance(首条, Mapping) or not 首条:
            raise ValueError("每条记录须是含至少一个字段的映射")
        字段 = tuple(首条)
        字段集合 = set(字段)
        列清单 = ", ".join(self.安全名称(名) for 名 in 字段)
        占位符 = ", ".join(["%s"] * len(字段))
        SQL = f"INSERT INTO {表} ({列清单}) VALUES ({占位符})"

        def 逐行取值():
            for 序号, 记录 in enumerate(chain((首条,), 输入), start=1):
                if not isinstance(记录, Mapping) or 记录.keys() != 字段集合:
                    raise ValueError(f"第 {序号} 条记录的字段与第一条不一致")
                yield tuple(记录[名] for 名 in 字段)

        if not 跳过重复:
            return self.分批执行(SQL, 逐行取值(), 每批条数)
        新增行数 = 0
        with self.事务范围():
            with self.连接.cursor() as 游标:
                for 数据 in 逐行取值():
                    try:
                        新增行数 += 游标.execute(SQL, 数据)
                    except IntegrityError as 错误:
                        if 错误.args[:1] != (1062,):
                            raise
        return 新增行数
