import sys
from typing import Any


def 覆盖打印(*内容: Any, 分隔符: str = " ") -> bool:
    """在当前控制台行覆盖打印内容。

    功能说明:
        - 将光标移动回当前行开头，再输出新的内容；
        - 每次调用都会刷新控制台，适合实时更新状态；
        - 多次调用时不会为每次输出新增一行；
        - 支持多个内容和自定义内容之间的分隔符。

    Args:
        *内容 (Any): 一个或多个需要打印的对象，行为类似 print()。
        分隔符 (str): 多个内容之间的连接符，默认是一个空格。

    Returns:
        bool: True：覆盖打印成功；
            False：参数或输出过程中出现异常。

    Notes:
        - 本函数默认不换行，而是使用回车符回到当前行开头；
        - 适合进度、状态、倒计时等短文本动态显示；
        - 在不支持 ANSI 控制符的环境中，清理旧内容的效果可能有所不同。
    """
    try:
        输出文本 = 分隔符.join(str(项目) for 项目 in 内容)
        sys.stdout.write(f"\r{输出文本}\033[K")
        sys.stdout.flush()
        return True
    except Exception:
        return False


if __name__ == "__main__":
    import time

    print("===== 示例1：覆盖更新普通文本 =====")
    for 数字 in range(3):
        覆盖打印(f"当前进度：{数字 + 1}/3")
        time.sleep(0.2)
    print()

    print("\n===== 示例2：覆盖显示百分比 =====")
    for 百分比 in (0, 25, 50, 75, 100):
        覆盖打印(f"完成度：{百分比}%")
        time.sleep(0.1)
    print()

    print("\n===== 示例3：覆盖显示倒计时 =====")
    for 剩余秒数 in range(3, 0, -1):
        覆盖打印(f"剩余 {剩余秒数} 秒")
        time.sleep(0.2)
    print()

    print("\n===== 示例4：同时打印多个内容 =====")
    覆盖打印("状态", "运行中", 分隔符="：")
    print()

    print("\n===== 示例5：覆盖较长内容后显示短内容 =====")
    覆盖打印("这是一段比较长的状态文本")
    time.sleep(0.2)
    覆盖打印("完成")
    print()

    print("\n===== 示例6：参数异常 =====")
    print("结果:", 覆盖打印("测试", 分隔符=None))

    # 示例7：应用场景，分批处理工作清单
    文件清单 = ["一月.csv", "二月.csv", "三月.csv"]
    for 序号, 文件名 in enumerate(文件清单, 1):
        覆盖打印(f"{序号}/{len(文件清单)}", 文件名)
    print()
