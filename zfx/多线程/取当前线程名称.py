from threading import current_thread


def 取当前线程名称() -> str:
    """返回正在执行这行代码的线程名称，便于给日志标注来源。

    功能说明:
        返回正在执行这行代码的线程名称，便于给日志标注来源。

    Returns:
        str: 返回字符串。新建线程可以指定自己的名称，线程池可使用线程名前缀。
        名称可以重复，业务任务的唯一编号应由调用方另行保存。
    """
    return current_thread().name


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    from threading import Thread

    print("示例1：查看脚本入口的线程名")
    print(取当前线程名称())

    print("示例2：用线程名组成一条日志")
    print(f"[{取当前线程名称()}] 正在读取配置")

    print("示例3：自定义线程名称")
    名称表 = []
    工作者 = Thread(target=lambda: 名称表.append(取当前线程名称()), name="日报导出")
    工作者.start()
    工作者.join(timeout=3)
    print(名称表)

    print("示例4：两个工作线程可以使用相同名称")
    with ThreadPoolExecutor(max_workers=1) as 一组, ThreadPoolExecutor(max_workers=1) as 二组:
        # 模拟两个部门都给自己的工作线程起名“审核”。
        def 审核():
            current_thread().name = "审核"
            return 取当前线程名称()

        print(一组.submit(审核).result(timeout=3), 二组.submit(审核).result(timeout=3))

    print("示例5：函数不接收指定线程作为参数")
    try:
        取当前线程名称(None)
    except TypeError:
        print("只能读取调用方线程的名称")

    print("示例6：应用场景：将任务编号和执行线程一同写进交接记录")
    with ThreadPoolExecutor(max_workers=2, thread_name_prefix="报表") as 池:
        def 记录(编号):
            return {"任务": 编号, "线程": 取当前线程名称()}

        print(list(池.map(记录, ["六月", "七月"], timeout=3)))
