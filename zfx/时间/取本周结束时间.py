from datetime import datetime, timedelta


def 取本周结束时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在周的结束时间。

    功能说明:
        - 这个函数用于找到某一天所在那一周的最后一秒，也就是周日的 ``23:59:59``。
        - 你可以传入日期，也可以传入完整时间，函数都会先定位到那一周。
        - 如果不传参数，函数就按今天所在周来计算。
        - 输入内容不合法时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回本周周日的时间字符串；失败时返回 ``None``。
    """
    try:
        if 时间字符串 is None:
            日期对象 = datetime.now().date()
        else:
            时间字符串 = 时间字符串.strip()
            if len(时间字符串) == 10:
                日期对象 = datetime.strptime(时间字符串, "%Y-%m-%d").date()
            else:
                日期对象 = datetime.strptime(时间字符串, "%Y-%m-%d %H:%M:%S").date()

        周开始日期 = 日期对象 - timedelta(days=日期对象.weekday())
        周结束日期 = 周开始日期 + timedelta(days=6)
        return f"{周结束日期} 23:59:59"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：传入日期，取这一周的结束时间 =====")
    print("结果:", 取本周结束时间("2026-03-20"))

    print("\n===== 示例2：传入完整时间，取这一周的结束时间 =====")
    print("结果:", 取本周结束时间("2026-03-20 18:30:45"))

    print("\n===== 示例3：不传参数，取当前这一周的结束时间 =====")
    print("结果:", 取本周结束时间())

    print("\n===== 示例4：输入错误格式 =====")
    print("结果:", 取本周结束时间("2026/03/20"))

    print("\n===== 示例5：输入不存在的日期 =====")
    print("结果:", 取本周结束时间("2026-02-30"))

    print("\n===== 示例6：应用场景-生成周报统计截止时间 =====")
    订单时间 = "2026-03-19 22:15:00"
    周报结束 = 取本周结束时间(订单时间)
    print("周报统计区间结束:", 周报结束)
