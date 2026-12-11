import calendar
from datetime import datetime


def 取本季度结束时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在季度的结束时间。

    功能说明:
        - 这个函数用于找到某个季度最后一天的 ``23:59:59``。
        - 支持传入日期，也支持传入完整时间。
        - 不传参数时，默认按当前季度计算。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回本季度结束时间；失败时返回 ``None``。
    """
    try:
        if 时间字符串 is None:
            时间对象 = datetime.now()
        else:
            时间字符串 = 时间字符串.strip()
            if len(时间字符串) == 10:
                时间对象 = datetime.strptime(时间字符串, "%Y-%m-%d")
            else:
                时间对象 = datetime.strptime(时间字符串, "%Y-%m-%d %H:%M:%S")

        结束月份 = ((时间对象.month - 1) // 3) * 3 + 3
        月末天数 = calendar.monthrange(时间对象.year, 结束月份)[1]
        return f"{时间对象.year}-{结束月份:02}-{月末天数:02} 23:59:59"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：第一季度日期 =====")
    print("结果:", 取本季度结束时间("2026-02-20"))

    print("\n===== 示例2：第二季度日期 =====")
    print("结果:", 取本季度结束时间("2026-04-20"))

    print("\n===== 示例3：传入完整时间 =====")
    print("结果:", 取本季度结束时间("2026-08-20 10:30:00"))

    print("\n===== 示例4：不传参数 =====")
    print("结果:", 取本季度结束时间())

    print("\n===== 示例5：输入错误格式 =====")
    print("结果:", 取本季度结束时间("2026/08/20"))

    print("\n===== 示例6：应用场景-生成季度报表截止时间 =====")
    print("季度结束:", 取本季度结束时间("2026-11-15 08:00:00"))
