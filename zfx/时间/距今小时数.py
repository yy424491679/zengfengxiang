from datetime import datetime


def 距今小时数(时间字符串: str) -> float | None:
    """计算某个时间距离现在相差多少小时。

    功能说明:
        - 这个函数用于比较目标时间和当前系统时间之间的小时差。
        - 目标时间在未来时返回正数，已经过去时返回负数。
        - 适合做工单超时、活动开始倒计时和提醒判断。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str): 目标时间字符串，格式为 ``YYYY-MM-DD HH:MM:SS``。

    Returns:
        float | None: 成功时返回小时差；失败时返回 ``None``。
    """
    try:
        给定时间 = datetime.strptime(时间字符串.strip(), "%Y-%m-%d %H:%M:%S")
        当前时间 = datetime.now()
        return (给定时间 - 当前时间).total_seconds() / 3600
    except Exception:
        return None


if __name__ == "__main__":
    from datetime import timedelta

    print("===== 示例1：目标时间在未来 =====")
    未来时间 = (datetime.now() + timedelta(hours=12)).strftime("%Y-%m-%d %H:%M:%S")
    print("结果:", 距今小时数(未来时间))

    print("\n===== 示例2：目标时间在过去 =====")
    过去时间 = (datetime.now() - timedelta(hours=12)).strftime("%Y-%m-%d %H:%M:%S")
    print("结果:", 距今小时数(过去时间))

    print("\n===== 示例3：目标时间就是现在附近 =====")
    当前时间 = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("结果:", 距今小时数(当前时间))

    print("\n===== 示例4：输入错误格式 =====")
    print("结果:", 距今小时数("2026/03/20"))

    print("\n===== 示例5：输入空字符串 =====")
    print("结果:", 距今小时数(""))

    print("\n===== 示例6：应用场景-查看活动开始前还剩多少小时 =====")
    活动时间 = (datetime.now() + timedelta(hours=6)).strftime("%Y-%m-%d %H:%M:%S")
    print("结果:", 距今小时数(活动时间))
