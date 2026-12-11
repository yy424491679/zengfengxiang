def 去除连续空行(文本):
    """将连续的空白行压缩为一行。

    功能说明:
        将每段连续空白行压成一行，行内包含非空白字符的文本不参与压缩。

    Args:
        文本 (str): 传入要处理的字符串。

    Returns:
        str | Literal[False]: 返回处理后的文本。失败返回 False。
    """
    try:
        if not isinstance(文本, str):
            return False
        结果 = []
        上一行为空行 = False
        for 行 in 文本.splitlines():
            当前行为空行 = not 行.strip()
            if 当前行为空行 and 上一行为空行:
                continue
            结果.append(行)
            上一行为空行 = 当前行为空行
        return "\n".join(结果)
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：压缩连续空行 =====")
    print("结果:", 去除连续空行("第一行\n\n\n第二行"))
    print("\n===== 示例2：连续空格行只保留一行 =====")
    print("结果:", 去除连续空行("A\n \n  \nB"))
    print("\n===== 示例3：混合空白行 =====")
    print("结果:", 去除连续空行("A\n\n\t\n \nB"))
    print("\n===== 示例4：单个空行保持不变 =====")
    print("结果:", 去除连续空行("A\n\nB"))
    print("\n===== 示例5：没有连续空行 =====")
    print("结果:", 去除连续空行("A\nB\nC"))
    print("\n===== 示例6：参数异常 =====")
    print("结果:", 去除连续空行(None))

    # 示例7：应用场景，把通知排成统一的段落
    段落 = ["发货通知", "请核对地址", "谢谢配合"]
    粘贴文本 = "\n\n\n\n".join(段落)
    print(去除连续空行(粘贴文本))
