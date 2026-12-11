def 打印_调试_强制打印(*args, **kwargs):
    """始终输出一条消息，即使已经关闭了普通调试输出。

    功能说明:
        即便普通调试输出已经关闭，也会把给定内容交给 print。

    Args:
        *args (object): 按顺序打印的各个对象。
        **kwargs (object): 传给 print 的关键字选项，可设置 sep、end、file 和 flush。

    Returns:
        None: 无论调试开关是否开启都打印内容，完成后返回 None。

    Notes:
        args 是要显示的值，kwargs 可设置 sep、end、file 和 flush，含义与 print 相同。
    """
    print(*args, **kwargs)



if __name__ == "__main__":
    # 示例1：输出一句话
    打印_调试_强制打印("服务已就绪")

    # 示例2：使用自定义分隔符
    打印_调试_强制打印("任务", 3, sep=" / ")

    # 示例3：空参数仅输出换行
    打印_调试_强制打印()

    # 示例4：写入内存中的文本流
    from io import StringIO
    缓冲区 = StringIO()
    打印_调试_强制打印("收到回执", file=缓冲区)
    print(缓冲区.getvalue().strip())

    # 示例5：捕获拼错参数名时的错误
    try:
        打印_调试_强制打印("测试", 不存在的参数=True)
    except TypeError:
        print("请核对 print 的关键字参数")

    # 示例6：应用场景：记录每批的结果并汇总数量
    批次结果 = {"上午": 5, "下午": 7}
    for 批次, 数量 in 批次结果.items():
        打印_调试_强制打印(批次, 数量, sep="：")
    打印_调试_强制打印("合计", sum(批次结果.values()))
