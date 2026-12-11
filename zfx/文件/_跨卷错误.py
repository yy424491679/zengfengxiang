import errno


def _跨卷错误(错误):
    """判断文件操作是否因为跨磁盘而失败。

    功能说明:
        从系统错误中识别“源和目标不在同一磁盘”，让调用方决定是否改用跨卷复制。

    Args:
        错误 (OSError): 刚刚捕获的文件操作异常。

    Returns:
        bool: POSIX 的 EXDEV 或 Windows 错误码 17 返回 True，其他情况返回 False。
    """
    return 错误.errno == errno.EXDEV or getattr(错误, "winerror", None) == 17


if __name__ == "__main__":
    print("示例1：模拟跨卷错误")
    print(_跨卷错误(OSError(errno.EXDEV, "跨卷")))

    print("示例2：缺少文件")
    print(_跨卷错误(FileNotFoundError()))

    print("示例3：权限不足")
    print(_跨卷错误(PermissionError()))

    print("示例4：文件已存在")
    print(_跨卷错误(FileExistsError()))

    print("示例5：Windows 使用错误码 17")
    错误 = OSError("设备不同")
    错误.winerror = 17
    print(_跨卷错误(错误))

    print("示例6：应用场景：根据错误登记后续步骤")
    错误 = OSError(errno.EXDEV, "目标在其他磁盘")
    print("需要跨盘复制" if _跨卷错误(错误) else "停止操作")
