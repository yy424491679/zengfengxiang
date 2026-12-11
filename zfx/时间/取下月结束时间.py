from datetime import datetime, timedelta


def 取下月结束时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在“下个月”的结束时间。

    功能说明:
        - 这个函数用于找到下个月最后一天的 ``23:59:59``。
        - 支持传入日期，也支持传入完整时间。
        - 不传参数时，默认按当前日期所在月份往后推一个月。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回下月结束时间；失败时返回 ``None``。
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

        if 日期对象.month == 12:
            下下月月初 = 日期对象.replace(year=日期对象.year + 1, month=2, day=1)
        elif 日期对象.month == 11:
            下下月月初 = 日期对象.replace(month=1, year=日期对象.year + 1, day=1)
        else:
            下下月月初 = 日期对象.replace(month=日期对象.month + 2, day=1)

        下月月底 = 下下月月初 - timedelta(days=1)
        return f"{下月月底} 23:59:59"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：传入日期，取下月结束时间 =====")
    print("结果:", 取下月结束时间("2026-03-20"))

    print("\n===== 示例2：传入完整时间，取下月结束时间 =====")
    print("结果:", 取下月结束时间("2026-03-20 18:30:45"))

    print("\n===== 示例3：不传参数，取当前的下月结束时间 =====")
    print("结果:", 取下月结束时间())

    print("\n===== 示例4：跨年场景 =====")
    print("结果:", 取下月结束时间("2026-12-15"))

    print("\n===== 示例5：输入错误格式 =====")
    print("结果:", 取下月结束时间("2026/03/20"))

    print("\n===== 示例6：应用场景-生成下月月报截止时间 =====")
    print("月报结束:", 取下月结束时间("2026-03-20 09:00:00"))
