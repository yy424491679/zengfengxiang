from datetime import datetime, timedelta


def 取本周开始时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在周的开始时间。

    功能说明:
        - 这个函数用于找到某一天所在那一周的第一秒，也就是周一的 ``00:00:00``。
        - 你可以传入日期字符串，也可以传入带时分秒的完整时间字符串。
        - 如果不传参数，函数会直接按今天来计算。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回本周周一的时间字符串；失败时返回 ``None``。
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
        return f"{周开始日期} 00:00:00"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：传入日期，取这一周的开始时间 =====")
    print("结果:", 取本周开始时间("2026-03-20"))

    print("\n===== 示例2：传入完整时间，取这一周的开始时间 =====")
    print("结果:", 取本周开始时间("2026-03-20 18:30:45"))

    print("\n===== 示例3：不传参数，取当前这一周的开始时间 =====")
    print("结果:", 取本周开始时间())

    print("\n===== 示例4：输入错误格式 =====")
    print("结果:", 取本周开始时间("2026/03/20"))

    print("\n===== 示例5：输入不存在的日期 =====")
    print("结果:", 取本周开始时间("2026-02-30"))

    print("\n===== 示例6：应用场景-生成周报统计起始时间 =====")
    订单时间 = "2026-03-19 22:15:00"
    周报开始 = 取本周开始时间(订单时间)
    print("周报统计区间开始:", 周报开始)
