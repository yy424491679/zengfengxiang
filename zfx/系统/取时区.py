import datetime


def 取时区():
    """获取当前系统的时区名称。

    功能说明:
        - 这个函数用于读取当前系统时间所对应的时区信息。
        - 它适合在日志记录、跨时区程序、接口调试和环境检查时使用。
        - 如果系统没有成功返回时区名称，函数会返回 ``None``，而不是直接报错。

    返回值
        成功时返回时区字符串；失败时返回 ``None``。
    """
    try:
        当前时间 = datetime.datetime.now().astimezone()
        时区信息 = 当前时间.tzinfo
        return str(时区信息) if 时区信息 is not None else None
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-直接获取系统时区 =====")
    print("结果:", 取时区())

    print("\n===== 示例2：基础用法-配合当前时间一起输出 =====")
    print("结果:", {"当前时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "时区": 取时区()})

    print("\n===== 示例3：边界情况-判断是否成功获取时区 =====")
    结果 = 取时区()
    print("结果:", 结果 is not None)

    print("\n===== 示例4：边界情况-查看返回值类型 =====")
    结果 = 取时区()
    print("结果:", type(结果).__name__ if 结果 is not None else None)

    print("\n===== 示例5：异常情况-函数失败时会返回None =====")
    print("结果:", 取时区())

    print("\n===== 示例6：应用场景-生成带时区的环境信息 =====")
    环境信息 = {
        "服务器名称": "本机",
        "系统时区": 取时区(),
    }
    print("结果:", 环境信息)
