from typing import Any, Optional


def 打印并等待输入(提示: Any) -> Optional[str]:
    """
    打印提示内容后等待用户输入。

    功能说明:
        - 先将提示内容打印到控制台；
        - 等待用户输入一行内容并返回；
        - 将“打印提示”和“等待输入”两个动作合并为一次调用；
        - 适合命令行交互、操作确认、测试暂停和流程选择。

    参数
        提示 (Any): 打印给用户看的提示内容，可以是任意对象。

    返回值
        str | None:
            成功时返回用户输入的文本，不包含结尾换行符；
            输入或执行过程中出现异常时返回 None。

    使用说明
        - 用户直接按回车时返回空字符串；
        - 返回结果始终是字符串，不会自动转换为数字或其他类型；
        - 需要在命令行或支持标准输入的环境中使用。
    """
    try:
        print(提示)
        return input()
    except Exception:
        return None


if __name__ == "__main__":
    # 示例1：读取回答
    from unittest.mock import patch
    with patch("builtins.input", return_value="同意"):
        print(打印并等待输入("是否同意？"))

    # 示例2：保留数字文本
    with patch("builtins.input", return_value="007"):
        print(打印并等待输入("编号"))

    # 示例3：直接按回车
    with patch("builtins.input", return_value=""):
        print(repr(打印并等待输入("可留空")))

    # 示例4：保留输入的空格
    with patch("builtins.input", return_value=" 备注 "):
        print(repr(打印并等待输入("备注")))

    # 示例5：输入流断开时
    with patch("builtins.input", side_effect=EOFError):
        print(打印并等待输入("继续？"))

    # 示例6：应用场景：收集两项表单内容
    with patch("builtins.input", side_effect=["小林", "成都"]):
        资料 = {字段: 打印并等待输入(字段) for 字段 in ["昵称", "城市"]}
    print(资料)
