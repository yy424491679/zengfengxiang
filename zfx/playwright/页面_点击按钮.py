def 页面_点击按钮(页面, 名称: str):
    """点击指定名称的按钮。

    功能说明:
        点击指定名称的按钮。

    Args:
        页面 (playwright.sync_api.Page): Playwright 的页面对象（由 初始化_普通模式 返回的字典中 "页面" 字段）。
        名称 (str): 字符串，按钮的可访问名称（渲染后用户实际看到/读到的文字，或 aria-label 的值）。

    Returns:
        bool: True 表示点击成功；False 表示失败，并打印异常信息。

    Notes:
        定位规则：
            - Playwright 使用 get_by_role("button", name=名称) 定位元素。
            - name 来源包括：
                1. 按钮内的可见文字，例如 <button>提交</button> → 名称="提交"
                2. aria-label 属性，例如 <button aria-label="提交"></button> → 名称="提交"
                3. aria-labelledby 指定的文本
            - 所以 "名称" 并不是 class 或 id，而是用户在页面上看到的文字。

    Examples:
        结果 = 初始化_普通模式()
        if 结果:
            页面 = 结果["页面"]
            页面_访问网页(页面, "https://example.com", 等待秒数=2)

            页面_点击按钮(页面, "Load more")  # 点击名称为“Load more”的按钮

            # 关闭
            结果["上下文"].close()
            结果["浏览器"].close()
            结果["引擎"].stop()
    """
    try:
        页面.get_by_role("button", name=名称).click()
        return True
    except Exception as e:
        print("点击按钮失败：", e)
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_点击按钮(页面, "保存"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_点击按钮(页面, "取消"))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_点击按钮(页面, "保存草稿"))

    # 示例4：页面对象不可用
    print(页面_点击按钮(None, "保存"))

    # 示例5：浏览器执行时报告错误
    页面.get_by_role.side_effect = RuntimeError("模拟页面失效")
    print(页面_点击按钮(页面, "保存"))

    # 示例6：从页面操作结果决定下一步
    页面.get_by_role.side_effect = None
    if 页面_点击按钮(页面, "保存"):
        print("已定位名为", 页面.get_by_role.call_args.kwargs["name"], "的按钮")
