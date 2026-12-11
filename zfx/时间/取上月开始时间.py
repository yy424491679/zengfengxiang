from datetime import datetime, timedelta


def 取上月开始时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在“上个月”的开始时间。

    功能说明:
        - 这个函数用于找到上个月 1 号的 ``00:00:00``。
        - 支持传入日期，也支持传入完整时间。
        - 不传参数时，默认按当前日期所在月份往前推一个月。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回上月开始时间；失败时返回 ``None``。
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

        本月月初 = 日期对象.replace(day=1)
        上月月底 = 本月月初 - timedelta(days=1)
        上月月初 = 上月月底.replace(day=1)
        return f"{上月月初} 00:00:00"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：传入日期，取上月开始时间 =====")
    print("结果:", 取上月开始时间("2026-03-20"))

    print("\n===== 示例2：传入完整时间，取上月开始时间 =====")
    print("结果:", 取上月开始时间("2026-03-20 18:30:45"))

    print("\n===== 示例3：不传参数，取当前的上月开始时间 =====")
    print("结果:", 取上月开始时间())

    print("\n===== 示例4：跨年场景 =====")
    print("结果:", 取上月开始时间("2026-01-15"))

    print("\n===== 示例5：输入错误格式 =====")
    print("结果:", 取上月开始时间("2026/03/20"))

    print("\n===== 示例6：应用场景-生成上月月报起始时间 =====")
    print("月报开始:", 取上月开始时间("2026-03-20 09:00:00"))
