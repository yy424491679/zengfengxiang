def 调试输出(*内容, **参数):
    """打印调试信息，等价于内置 print()，但名称更符合个人编程习惯。

    功能说明:
        按 print 的参数和关键字选项向输出流写入一条消息。

    Args:
        *内容 (object): 任意数量的要打印的对象。
        **参数 (object): 传递给 print() 的关键字参数，如 sep、end、file、flush 等。

    Returns:
        None: 在当前输出流显示内容，完成后返回 None。

    Examples:
        调试输出("测试", 123, sep=" - ", end="!\\n")
    """
    print(*内容, **参数)


if __name__ == "__main__":
    # 示例1：查看消息
    调试输出("已连接")

    # 示例2：自定义分隔符
    调试输出("数量", 12, sep="=")

    # 示例3：空参数
    调试输出()

    # 示例4：捕获输出文本
    from io import StringIO
    日志 = StringIO()
    调试输出("已完成", file=日志)
    print(日志.getvalue().strip())

    # 示例5：不支持的关键字
    try:
        调试输出("测试", 颜色=True)
    except TypeError:
        print("请使用 print 支持的关键字")

    # 示例6：应用场景：按编号记录订单核对结果
    订单 = [(101, True), (102, False)]
    for 编号, 通过 in 订单:
        调试输出(编号, "通过" if 通过 else "复查", sep="：")
