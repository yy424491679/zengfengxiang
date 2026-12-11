import random


def 生成随机mac():
    """生成一个随机 MAC 地址字符串。

    功能说明:
        - 这个函数用于随机生成一个形如 ``AA:BB:CC:DD:EE:FF`` 的 MAC 地址文本。
        - 它适合做测试数据、演示数据、模拟设备标识这类场景。
        - 返回的是随机结果，不代表真实网卡地址，也不会自动修改系统网卡配置。

    Returns:
        str | None: 成功时返回随机 MAC 地址字符串；失败时返回 ``None``。
    """
    try:
        第一字节 = random.randint(0x00, 0xFF)
        第一字节 = (第一字节 | 0x02) & 0xFE
        后五段 = [random.randint(0x00, 0xFF) for _ in range(5)]
        全部字节 = [第一字节] + 后五段
        return ":".join(f"{字节:02X}" for 字节 in 全部字节)
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-生成一个随机MAC =====")
    print("结果:", 生成随机mac())

    print("\n===== 示例2：基础用法-连续生成两个随机MAC =====")
    print("结果1:", 生成随机mac())
    print("结果2:", 生成随机mac())

    print("\n===== 示例3：边界情况-查看返回值长度 =====")
    结果 = 生成随机mac()
    print("结果:", len(结果) if 结果 else None)

    print("\n===== 示例4：边界情况-查看是否包含冒号分隔符 =====")
    结果 = 生成随机mac()
    print("结果:", ":" in 结果 if 结果 else None)

    print("\n===== 示例5：异常情况-函数失败时会返回None =====")
    print("结果:", 生成随机mac())

    print("\n===== 示例6：应用场景-生成测试设备的模拟网卡地址 =====")
    测试设备 = {
        "设备名": "模拟打印机01",
        "MAC地址": 生成随机mac(),
    }
    print("结果:", 测试设备)
