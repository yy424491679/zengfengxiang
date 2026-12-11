def 打印_调试_普通打印(*args, **kwargs):
    """按当前调试开关打印消息；关闭时略过整条输出。

    功能说明:
        开启调试时转交给 print，关闭时跳过本条输出。

    Args:
        *args (object): 按顺序打印的各个对象。
        **kwargs (object): 传给 print 的关键字选项，可设置 sep、end、file 和 flush。

    Returns:
        None: 开关启用时打印内容，调用后返回 None。

    Notes:
        args 是要显示的值，kwargs 可设置 sep、end、file 和 flush，含义与 print 相同。
    """
    if __package__:
        from . import zprint
    else:
        import zprint
    if zprint._enabled:
        print(*args, **kwargs)



if __name__ == "__main__":
    # 示例1：输出一句话
    打印_调试_普通打印("服务已就绪")

    # 示例2：使用自定义分隔符
    打印_调试_普通打印("任务", 3, sep=" / ")

    # 示例3：空参数仅输出换行
    打印_调试_普通打印()

    # 示例4：写入内存中的文本流
    from io import StringIO
    缓冲区 = StringIO()
    打印_调试_普通打印("收到回执", file=缓冲区)
    print(缓冲区.getvalue().strip())

    # 示例5：捕获拼错参数名时的错误
    try:
        打印_调试_普通打印("测试", 不存在的参数=True)
    except TypeError:
        print("请核对 print 的关键字参数")

    # 示例6：应用场景：记录每批的结果并汇总数量
    批次结果 = {"上午": 5, "下午": 7}
    for 批次, 数量 in 批次结果.items():
        打印_调试_普通打印(批次, 数量, sep="：")
    打印_调试_普通打印("合计", sum(批次结果.values()))
