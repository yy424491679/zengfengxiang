import pyperclip


def 置剪辑版内容(参数):
    """把指定内容写入到系统剪贴板。

    功能说明:
        - 这个函数用于把任意常见数据转成文本后写入系统剪贴板。
        - 它适合做自动复制、生成临时口令、把结果交给用户手动粘贴等场景。
        - 如果写入失败，函数会返回 ``False``，这样你可以立即知道这一步没有成功。

    Args:
        参数 (object): 需要写入剪贴板的内容，可以是字符串、数字、列表、字典等。

    Returns:
        bool: 写入成功时返回 ``True``；失败时返回 ``False``。
    """
    try:
        pyperclip.copy(str(参数))
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(pyperclip, "copy") as 复制:
        print("示例1：复制文字")
        print(置剪辑版内容("日报"), 复制.call_args.args)

        print("示例2：传入数字")
        print(置剪辑版内容(12), 复制.call_args.args)

        print("示例3：传入空字符串")
        print(置剪辑版内容(""), 复制.call_args.args)

        print("示例4：传入多行文字")
        print(置剪辑版内容("早班\n晚班"), 复制.call_args.args)

        print("示例5：剪贴板被占用")
        复制.side_effect = RuntimeError("模拟占用")
        print(置剪辑版内容("草稿"))

        print("示例6：应用场景：生成可复制的交接摘要")
        复制.side_effect = None
        摘要 = "已完成：" + "、".join(["收款", "对账"])
        if 置剪辑版内容(摘要):
            print(复制.call_args.args[0])
