from datetime import datetime
from typing import Optional


def 打印系统时间(
    前缀: str = "",
    格式: Optional[str] = "%Y-%m-%d %H:%M:%S",
) -> bool:
    """
    打印当前系统时间，可自定义前缀与时间格式。

    功能说明:
        - 获取当前系统时间并按指定格式打印；
        - 支持添加前缀文本，用于标注任务执行阶段或日志信息；
        - 若格式字符串非法，将自动降级为默认格式 "%Y-%m-%d %H:%M:%S"；
        - 本函数不抛异常，是底层打印工具函数的安全实现。

    参数
        前缀 (str): 打印在时间前面的文本内容，默认空字符串。
        格式 (str | None): 时间格式化字符串，遵循 datetime.strftime 规则。
                           若为 None 或格式无效，将使用默认格式。

    返回值
        bool:
            True：打印成功；
            False：出现异常。

    使用说明
        - 若前缀不为空，会自动在前缀与时间之间加入一个空格；
        - 常见格式示例：
            "%H:%M:%S"
            "%Y-%m-%d"
            "%Y-%m-%d %H:%M:%S"
        - datetime.now() 获取本地系统时间。
    """
    try:
        时间对象 = datetime.now()

        # 优先尝试用户格式，不行则回退默认格式
        try:
            时间文本 = 时间对象.strftime(格式) if 格式 else 时间对象.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            时间文本 = 时间对象.strftime("%Y-%m-%d %H:%M:%S")

        # 处理前缀
        输出 = f"{前缀} {时间文本}" if 前缀 else 时间文本

        print(输出)
        return True

    except Exception:
        return False


if __name__ == "__main__":
    # 示例1：输出当前时间
    打印系统时间()

    # 示例2：显示前缀
    打印系统时间("检查时间：")

    # 示例3：只显示小时和分钟
    打印系统时间(格式="%H:%M")

    # 示例4：空格式
    打印系统时间(格式="")

    # 示例5：格式误传整数
    print(打印系统时间(格式=10))

    # 示例6：应用场景：为批次记录开始与完成时间
    for 批次 in ["A", "B"]:
        打印系统时间(前缀=f"{批次}批开始 ")
        print("检查批次", 批次)
        打印系统时间(前缀=f"{批次}批完成 ")
