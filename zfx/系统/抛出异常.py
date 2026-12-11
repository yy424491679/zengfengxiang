import signal
import time
from threading import Event
from typing import NoReturn


def 抛出异常(提示内容: str) -> NoReturn:
    """打印异常说明并让程序进入永久等待状态。

    功能说明:
        - 这个函数用于在出现严重错误时，打印一段异常说明，然后让程序停在原地不再继续往下执行。
        - 它不是 Python 常见的 ``raise`` 写法，而是用“提示 + 长时间挂起”的方式阻止程序继续运行。
        - 这个函数一旦真正执行，就不会自动返回，所以更适合你明确想让程序彻底停住的场景。

    参数
        提示内容: 要显示给用户的异常说明文字。
    """
    系统时间 = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"程序异常：{提示内容}\n程序已进入安全保护状态 | {系统时间}。")
    _屏蔽中断信号()
    _永久休眠()


def _屏蔽中断信号() -> None:
    try:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    except Exception:
        pass
    try:
        if hasattr(signal, "SIGBREAK"):
            signal.signal(signal.SIGBREAK, signal.SIG_IGN)
    except Exception:
        pass


def _永久休眠() -> NoReturn:
    while True:
        try:
            Event().wait(3600)
        except BaseException:
            try:
                time.sleep(3600)
            except BaseException:
                continue


if __name__ == "__main__":
    print("===== 示例1：基础用法-本函数需要传入提示文字 =====")
    print("结果:", '例如：抛出异常("配置文件缺失")')

    print("\n===== 示例2：边界情况-示例默认不真的执行永久挂起 =====")
    是否执行 = False
    if 是否执行:
        抛出异常("演示异常")
    else:
        print("结果:", "未执行，避免当前脚本进入永久等待。")

    print("\n===== 示例3：边界情况-提示文字可以写得很明确 =====")
    print("结果:", '例如：抛出异常("数据库连接失败，请检查配置")')

    print("\n===== 示例4：异常情况-真正执行后程序不会自动继续 =====")
    print("结果:", "这个函数适合用在你明确不希望程序继续运行的场景。")

    print("\n===== 示例5：异常情况-不适合作为普通流程控制使用 =====")
    print("结果:", "普通错误更建议返回结果或使用常规异常机制。")

    print("\n===== 示例6：应用场景-检测到关键配置缺失时阻止程序继续执行 =====")
    配置是否完整 = False
    if 配置是否完整:
        print("结果:", "配置完整，继续运行。")
    else:
        print("结果:", {"配置是否完整": 配置是否完整, "建议调用": '抛出异常("关键配置缺失")'})
