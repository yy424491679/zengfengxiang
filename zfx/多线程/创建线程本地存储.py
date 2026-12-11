from threading import local


def 创建线程本地存储() -> local:
    """创建一个可以被多个线程共同持有的对象。

    功能说明:
        各线程在上面设置的属性只对当前线程可见，
        适合保存工作线程的日志来源、初始化信息或连接句柄。

    Returns:
        local: 返回标准库 threading.local 对象。在当前线程首次设置属性之前，可用 getattr 指定默认值。
        在线程池中，后续任务如果复用同一工作线程，就能读到该线程之前设置的值。
        只属于一项任务的数据，应在任务结束时通过 finally 删除，或在下一项任务开始时重新设置。
        将同一个列表等可变对象主动赋给不同线程时，各属性会引用这一份列表。
    """
    return local()


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    print("示例1：在当前线程记录日志来源")
    状态 = 创建线程本地存储()
    状态.来源 = "导出服务"
    print(状态.来源)

    print("示例2：未初始化的属性可以返回默认值")
    状态 = 创建线程本地存储()
    print(getattr(状态, "语言", "中文"))

    print("示例3：两个存储对象分别管理自己的属性")
    首批 = 创建线程本地存储()
    次批 = 创建线程本地存储()
    首批.名称 = "早班"
    print(首批.名称, getattr(次批, "名称", "尚未设置"))

    print("示例4：子线程不会继承主线程设置的属性")
    状态 = 创建线程本地存储()
    状态.用户 = "主线程用户"
    with ThreadPoolExecutor(max_workers=1) as 池:
        用户 = 池.submit(getattr, 状态, "用户", "尚未登录").result(timeout=3)
    print("主线程", 状态.用户, "工作线程", 用户)

    print("示例5：直接读取未定义属性会抛出异常")
    状态 = 创建线程本地存储()
    try:
        print(状态.尚未定义的字段)
    except AttributeError:
        print("先给这个线程设置属性，或使用 getattr 提供默认值")

    print("示例6：应用场景：同一报表线程保留批次，但每笔订单结束后清除单号")
    状态 = 创建线程本地存储()

    def 处理订单(单号):
        状态.单号 = 单号
        try:
            return f"{状态.批次}：{状态.单号}"
        finally:
            del 状态.单号

    with ThreadPoolExecutor(max_workers=1) as 池:
        池.submit(setattr, 状态, "批次", "六月").result(timeout=3)
        for 单号 in ("A12", "A13"):
            print(池.submit(处理订单, 单号).result(timeout=3))
        print("保留批次", 池.submit(getattr, 状态, "批次").result(timeout=3))
        print("残留单号", 池.submit(getattr, 状态, "单号", None).result(timeout=3))
