def 页面_删除元素子项(页面, 容器选择器: str, 子项选择器: str):
    """删除指定容器下的所有子项元素。

    功能说明:
        常用于清空列表、移除广告卡片、或在测试中重置页面状态。

    Args:
        页面 (playwright.sync_api.Page): Playwright 页面对象（sync）。
        容器选择器 (str): 字符串，父容器 CSS 选择器。
            例如 ".container"、"#main"
        子项选择器 (str): 字符串，子元素 CSS 选择器。
            例如 "li"、".card"、"div.product"

    Returns:
        bool: True 表示删除成功；False 表示失败，并打印错误信息。

    Notes:
        1) 选择器会拼接为 f"{容器选择器} {子项选择器}"，请确保层级关系正确。
        2) 若只想删除某一类元素（而非全部），可在 子项选择器 中加入更精确的条件。
        3) 删除操作不可恢复，执行后 DOM 节点会被移除。

    Examples:
        # 删除容器下的所有 li
        页面_删除元素子项(页面, ".SearchProductGrid-module__container___jew-i", "li")

        # 删除容器下的所有 class="ad" 的卡片
        页面_删除元素子项(页面, ".main-list", ".ad")
    """
    try:
        选择器 = f"{容器选择器} {子项选择器}".strip()
        页面.evaluate(f"""
            (sel) => {{
                const els = document.querySelectorAll(sel);
                els.forEach(el => el.remove());
            }}
        """, 选择器)
        return True
    except Exception as e:
        print(f"删除子项元素失败：容器={容器选择器}, 子项={子项选择器}, 错误：{e}")
        return False


if __name__ == "__main__":
    from unittest.mock import Mock

    # 模拟已打开的页面，示例不会启动浏览器。
    页面 = Mock()

    # 示例1：完成一次页面操作
    print(页面_删除元素子项(页面, "#files", ".draft"))

    # 示例2：换一个目标或使用另一种选项
    print(页面_删除元素子项(页面, "#files", ".old"))

    # 示例3：指定范围、等待时间或边界输入
    print(页面_删除元素子项(页面, "#empty", "li"))

    # 示例4：页面对象不可用
    print(页面_删除元素子项(None, "#files", ".draft"))

    # 示例5：浏览器执行时报告错误
    页面.evaluate.side_effect = RuntimeError("模拟页面失效")
    print(页面_删除元素子项(页面, "#files", ".draft"))

    # 示例6：从页面操作结果决定下一步
    页面.evaluate.side_effect = None
    if 页面_删除元素子项(页面, "#files", ".draft"):
        print("清除的范围", 页面.evaluate.call_args.args[1])
