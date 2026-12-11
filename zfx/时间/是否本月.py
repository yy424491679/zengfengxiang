from datetime import datetime


def 是否本月(时间字符串: str) -> bool:
    """判断某个时间是不是在本月内。

    功能说明:
        - 这个函数用于判断传入时间的年月是否和当前年月相同。
        - 输入内容必须是 ``YYYY-MM-DD HH:MM:SS`` 格式。
        - 只比较年份和月份，不比较日和时分秒。
        - 输入格式不正确时，函数返回 ``False``。

    Args:
        时间字符串 (str): 要判断的时间字符串。

    Returns:
        bool: 属于本月返回 ``True``，否则返回 ``False``。
    """
    try:
        输入时间 = datetime.strptime(时间字符串.strip(), "%Y-%m-%d %H:%M:%S")
        当前时间 = datetime.now()
        return 输入时间.year == 当前时间.year and 输入时间.month == 当前时间.month
    except Exception:
        return False


if __name__ == "__main__":
    今天时间 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("===== 示例1：传入今天的时间 =====")
    print("结果:", 是否本月(今天时间))

    print("\n===== 示例2：传入本月其他时间 =====")
    print("结果:", 是否本月(datetime.now().strftime("%Y-%m-01 08:00:00")))

    print("\n===== 示例3：传入其他月份时间 =====")
    print("结果:", 是否本月("2020-01-01 12:00:00"))

    print("\n===== 示例4：输入错误格式 =====")
    print("结果:", 是否本月("2026/03/20"))

    print("\n===== 示例5：输入空字符串 =====")
    print("结果:", 是否本月(""))

    print("\n===== 示例6：应用场景-筛选本月新增用户 =====")
    print("是否本月新增:", 是否本月(今天时间))
