import pyperclip


def 取剪辑版内容到十六进制():
    """读取当前剪贴板内容，并转成十六进制文本。

    功能说明:
        - 这个函数用于把剪贴板里的文本按字节转成十六进制字符串。
        - 它适合查看文本编码、检查隐藏字符、分析接口签名原文这类场景。
        - 如果剪贴板为空，会返回空字符串；如果读取失败，则返回 ``None``。

    Returns:
        str | None: 成功时返回十六进制字符串；剪贴板为空时返回 ``""``；失败时返回 ``None``。
    """
    try:
        内容 = pyperclip.paste()
        if 内容 == "":
            return ""
        if 内容:
            字节内容 = 内容.encode("utf-8")
            return " ".join(hex(字节)[2:].zfill(2) for 字节 in 字节内容)
        return ""
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(pyperclip, "paste") as 粘贴:
        print("示例1：普通文本")
        粘贴.return_value = "order"
        print(取剪辑版内容到十六进制())

        print("示例2：中文文本")
        粘贴.return_value = "订单"
        print(取剪辑版内容到十六进制())

        print("示例3：空内容")
        粘贴.return_value = ""
        print(取剪辑版内容到十六进制())

        print("示例4：保留换行")
        粘贴.return_value = "早班\n晚班"
        print(取剪辑版内容到十六进制())

        print("示例5：当前无法读取")
        粘贴.side_effect = RuntimeError("模拟占用")
        print(取剪辑版内容到十六进制())

        print("示例6：应用场景：读取订单编号供下一步校验")
        粘贴.side_effect = None
        粘贴.return_value = "ORD-12"
        编号 = 取剪辑版内容到十六进制()
        print({"订单记录": 编号} if 编号 else "没有可用编号")
