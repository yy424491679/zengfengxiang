import hashlib


def 取硬盘特征字():
    """获取一个基于系统文件内容生成的硬盘特征字。

    功能说明:
        - 这个函数用于生成一个可重复获取的本机特征值，常用于做简单的设备标识。
        - 它当前不是直接读取硬盘序列号，而是读取系统文件的一部分内容后做哈希计算。
        - 如果读取失败或当前系统不支持，函数会返回 ``None``。

    返回值
        成功时返回整数形式的特征字；失败时返回 ``None``。
    """
    try:
        with open(r"C:\Windows\explorer.exe", "rb") as 文件:
            数据 = 文件.read(4096)
        哈希值 = hashlib.md5(数据).hexdigest()
        return int(哈希值, 16)
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-直接获取硬盘特征字 =====")
    print("结果:", 取硬盘特征字())

    print("\n===== 示例2：基础用法-查看返回值类型 =====")
    结果 = 取硬盘特征字()
    print("结果:", type(结果).__name__ if 结果 is not None else None)

    print("\n===== 示例3：边界情况-判断是否获取成功 =====")
    结果 = 取硬盘特征字()
    print("结果:", 结果 is not None)

    print("\n===== 示例4：边界情况-转成字符串展示 =====")
    结果 = 取硬盘特征字()
    print("结果:", str(结果) if 结果 is not None else None)

    print("\n===== 示例5：异常情况-不支持或失败时返回None =====")
    print("结果:", 取硬盘特征字())

    print("\n===== 示例6：应用场景-生成一条简单设备标识记录 =====")
    设备记录 = {
        "设备名": "收银机01",
        "硬盘特征字": 取硬盘特征字(),
    }
    print("结果:", 设备记录)
