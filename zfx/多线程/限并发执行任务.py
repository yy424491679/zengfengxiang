from concurrent.futures import ThreadPoolExecutor, FIRST_COMPLETED, wait


def 限并发执行任务(目标函数, 参数序列, 最大并发数=4):
    """将一批任务分配给固定数量的线程，并按输入顺序返回各项结果。

    功能说明:
        将一批任务分配给固定数量的线程，并按输入顺序返回各项结果。

    Args:
        目标函数 (Callable): 每项任务需要调用的函数。
        参数序列 (Iterable): 可迭代对象。元组会展开为位置参数，其他元素作为一个参数传入。
        最大并发数 (int): 同时运行的任务上限，默认 4，必须为大于零的整数。

    Returns:
        list: 全部完成后按输入顺序返回结果列表。空输入返回 []。运行期间至多保留“最大并发数”个待完成任务，
        已得到的结果保存在列表中，内存占用随结果数增长。

    Raises:
        TypeError: 参数不合法时抛出 TypeError 或 ValueError。
        ValueError: 参数不合法时抛出 TypeError 或 ValueError。

    Examples:
        >>> from zfx.多线程 import 限并发执行任务
        >>> 限并发执行任务(pow, [(2, 3), (3, 2)], 最大并发数=2)
        [8, 9]
    """
    if not callable(目标函数):
        raise TypeError("目标函数必须可调用")
    if isinstance(最大并发数, bool) or not isinstance(最大并发数, int) or 最大并发数 < 1:
        raise ValueError("最大并发数必须是大于零的整数")

    参数迭代器 = iter(参数序列)
    结果 = []
    待完成 = {}
    已取完 = False
    with ThreadPoolExecutor(max_workers=最大并发数) as 线程池:
        while 待完成 or not 已取完:
            while not 已取完 and len(待完成) < 最大并发数:
                try:
                    参数 = next(参数迭代器)
                except StopIteration:
                    已取完 = True
                    break
                参数组 = 参数 if isinstance(参数, tuple) else (参数,)
                待完成[线程池.submit(目标函数, *参数组)] = len(结果)
                结果.append(None)
            if 待完成:
                完成, _ = wait(待完成, return_when=FIRST_COMPLETED)
                for 任务 in 完成:
                    结果[待完成.pop(任务)] = 任务.result()
    return 结果


if __name__ == "__main__":
    print("示例1：单个数值参数")
    print(限并发执行任务(abs, [-1, -3]))

    print("示例2：每组展开多个参数")
    print(限并发执行任务(pow, [(2, 3), (4, 2)], 2))

    print("示例3：输入为空")
    print(限并发执行任务(str, []))

    print("示例4：并发数不能是零")
    try:
        限并发执行任务(str, [1], 0)
    except ValueError as 错误:
        print(错误)

    print("示例5：任务异常返回给调用者")
    try:
        限并发执行任务(int, ["不是数字"])
    except ValueError as 错误:
        print(错误)

    print("示例6：应用场景：将三张订单的小计按输入顺序列出来")
    订单 = [(2, 12), (3, 8), (1, 6)]
    小计 = 限并发执行任务(lambda 数量, 单价: 数量 * 单价, 订单, 2)
    print("各单小计", 小计, "总计", sum(小计))
