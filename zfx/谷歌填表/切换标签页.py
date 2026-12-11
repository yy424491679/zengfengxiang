def 切换标签页(驱动器对象, 索引):
    """切换到指定的标签页。

    功能说明:
        切换到指定的标签页。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 浏览器驱动对象。
        索引 (int): 标签页的索引，类型为整数，索引从 0 开始。

    Returns:
        bool: 成功返回 True；失败返回 False。
    """
    try:
        # 获取所有标签页的句柄
        handles = 驱动器对象.window_handles

        # 检查索引是否合法
        if 索引 < 0 or 索引 >= len(handles):
            raise IndexError("索引超出范围")

        # 切换到指定的标签页
        驱动器对象.switch_to.window(handles[索引])

        return True
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 驱动和元素都是模拟对象，不会打开浏览器。
    驱动 = Mock()
    元素 = Mock()
    驱动.window_handles = ["books", "details", "help"]

    # 示例1：切换第一个标签页
    print(切换标签页(驱动, 0))

    # 示例2：切换最后一个标签页
    print(切换标签页(驱动, 2), 驱动.switch_to.window.call_args)

    # 示例3：索引越过末尾
    print(切换标签页(驱动, 3))

    # 示例4：负数索引
    print(切换标签页(驱动, -1))

    # 示例5：会话已断开
    驱动.switch_to.window.side_effect = RuntimeError()
    print(切换标签页(驱动, 0))

    # 示例6：依次查看各标签页
    驱动.switch_to.window.side_effect = None
    for 索引, 句柄 in enumerate(驱动.window_handles):
        if 切换标签页(驱动, 索引):
            print("正在处理标签", 句柄)
