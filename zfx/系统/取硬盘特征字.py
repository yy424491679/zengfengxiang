import hashlib


def 取硬盘特征字():
    """获取一个基于系统文件内容生成的硬盘特征字。

    功能说明:
        读取 Windows 系统文件 explorer.exe 的前 4096 字节，并将其 MD5 转为整数；系统文件变化后结果也可能变化。
        - 这个函数用于生成一个可重复获取的本机特征值，常用于做简单的设备标识。
        - 它当前不是直接读取硬盘序列号，而是读取系统文件的一部分内容后做哈希计算。
        - 如果读取失败或当前系统不支持，函数会返回 ``None``。

    Returns:
        int | None: 成功时返回整数形式的特征字；失败时返回 ``None``。
    """
    try:
        with open(r"C:\Windows\explorer.exe", "rb") as 文件:
            数据 = 文件.read(4096)
        哈希值 = hashlib.md5(数据).hexdigest()
        return int(哈希值, 16)
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import mock_open, patch

    with patch("builtins.open", mock_open(read_data=b"demo")) as 打开:
        print("示例1：固定的系统文件样本")
        打开.return_value.read.return_value = b"demo"
        print(取硬盘特征字())

        print("示例2：空文件也可计算")
        打开.return_value.read.return_value = b""
        print(取硬盘特征字())

        print("示例3：内容变化后比较")
        打开.return_value.read.return_value = b"updated"
        print(取硬盘特征字())

        print("示例4：访问被拒绝")
        打开.side_effect = PermissionError()
        print(取硬盘特征字())

        print("示例5：系统文件不存在")
        打开.side_effect = FileNotFoundError()
        print(取硬盘特征字())

        print("示例6：应用场景：检查两次读取是否一致")
        打开.side_effect = None
        首次 = 取硬盘特征字()
        print("两次读取一致", 首次 == 取硬盘特征字())
