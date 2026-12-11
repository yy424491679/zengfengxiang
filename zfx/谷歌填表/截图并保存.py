def 截图并保存(驱动器对象, 文件路径):
    """对当前页面截图并保存为文件。

    功能说明:
        对当前页面截图并保存为文件。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 浏览器驱动对象。
        文件路径 (str): 保存截图的文件路径（包括文件名和扩展名，如 'screenshot.png'）。

    Returns:
        bool: 成功返回 True，失败返回 False。
    """
    try:
        # 截图并保存到指定路径
        驱动器对象.save_screenshot(文件路径)
        return True
    except Exception:
        return False  # 发生异常时返回 False


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import Mock

    驱动 = Mock()

    # 示例1：指定截图名称
    print(截图并保存(驱动, "preview.png"))

    # 示例2：确认提交给浏览器的文件路径
    截图并保存(驱动, "书单.png")
    print(驱动.save_screenshot.call_args)

    # 示例3：底层返回 False 但未抛异常时的兼容行为
    驱动.save_screenshot.return_value = False
    print(截图并保存(驱动, "test.png"))

    # 示例4：无驱动对象
    print(截图并保存(None, "missing.png"))

    # 示例5：目标位置不可写
    驱动.save_screenshot.side_effect = PermissionError()
    print(截图并保存(驱动, "readonly.png"))

    # 示例6：在临时目录保存模拟快照并检查文件是否存在
    with TemporaryDirectory() as 目录:
        目标 = Path(目录) / "book.png"
        驱动.save_screenshot.side_effect = lambda 路径: Path(路径).write_bytes(b"simulated screenshot")
        成功 = 截图并保存(驱动, str(目标))
        print("已保存", 成功 and 目标.is_file())
