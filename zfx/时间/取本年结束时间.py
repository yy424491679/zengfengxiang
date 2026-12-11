from datetime import datetime


def 取本年结束时间(时间字符串: str | None = None) -> str | None:
    """返回指定日期所在年份的结束时间。

    功能说明:
        - 这个函数用于找到某一年 12 月 31 日的 ``23:59:59``。
        - 支持传入日期，也支持传入完整时间。
        - 不传参数时，默认按当前年份计算。
        - 输入格式不正确时，函数返回 ``None``。

    Args:
        时间字符串 (str | None): ``YYYY-MM-DD`` 或 ``YYYY-MM-DD HH:MM:SS`` 格式的日期时间字符串。

    Returns:
        str | None: 成功时返回本年结束时间；失败时返回 ``None``。
    """
    try:
        if 时间字符串 is None:
            年份 = datetime.now().year
        else:
            时间字符串 = 时间字符串.strip()
            if len(时间字符串) == 10:
                年份 = datetime.strptime(时间字符串, "%Y-%m-%d").year
            else:
                年份 = datetime.strptime(时间字符串, "%Y-%m-%d %H:%M:%S").year
        return f"{年份}-12-31 23:59:59"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：传入日期，取本年结束时间 =====")
    print("结果:", 取本年结束时间("2026-03-20"))

    print("\n===== 示例2：传入完整时间，取本年结束时间 =====")
    print("结果:", 取本年结束时间("2026-03-20 18:30:45"))

    print("\n===== 示例3：不传参数，取当前年份结束时间 =====")
    print("结果:", 取本年结束时间())

    print("\n===== 示例4：跨年输入 =====")
    print("结果:", 取本年结束时间("2024-12-31"))

    print("\n===== 示例5：输入错误格式 =====")
    print("结果:", 取本年结束时间("2026/03/20"))

    print("\n===== 示例6：应用场景-生成年度报表截止时间 =====")
    print("年报结束:", 取本年结束时间("2026-08-15 09:00:00"))
