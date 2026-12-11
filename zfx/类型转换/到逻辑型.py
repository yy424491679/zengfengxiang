from typing import Any


def 到逻辑型(输入值: Any) -> bool:
    """按更贴近日常文本含义的规则将输入值转换为布尔值。

    功能说明:
        - 这个函数用于把输入值转换成更符合日常阅读习惯的逻辑值 ``True`` 或 ``False``。
        - 和 ``到布尔型`` 不同的是，它会额外识别 ``"true"``、``"false"``、``"yes"``、``"no"``、``"1"``、``"0"`` 这类常见文本。
        - 它特别适合处理配置文件、网页表单、接口参数这类“真假值写成字符串”的场景。

    Args:
        输入值 (Any): 任意需要转换的值。

    Returns:
        bool: 成功时返回逻辑值；失败时返回 ``False``。

    Examples:
        >>> 到逻辑型(" False ")
        False
        >>> 到逻辑型("否")  # 未列入假值词表的非空文本
        True
    """
    try:
        if isinstance(输入值, str):
            值 = 输入值.strip().lower()
            if 值 in ("false", "no", "n", "off", "0", ""):
                return False
            if 值 in ("true", "yes", "y", "on", "1"):
                return True
            return True

        return bool(输入值)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：基础用法-文本true转逻辑型 =====")
    数据 = "true"
    print("结果:", 到逻辑型(数据))

    print("\n===== 示例2：基础用法-文本false转逻辑型 =====")
    数据 = "false"
    print("结果:", 到逻辑型(数据))

    print("\n===== 示例3：边界情况-数字字符串0转逻辑型 =====")
    数据 = "0"
    print("结果:", 到逻辑型(数据))

    print("\n===== 示例4：边界情况-数字字符串1转逻辑型 =====")
    数据 = "1"
    print("结果:", 到逻辑型(数据))

    print("\n===== 示例5：异常情况-普通非空文本默认视为True =====")
    数据 = "上海仓已启用"
    print("结果:", 到逻辑型(数据))

    print("\n===== 示例6：应用场景-读取配置开关并决定是否继续执行 =====")
    配置值 = "off"
    是否启用自动同步 = 到逻辑型(配置值)
    print("结果:", 是否启用自动同步)
