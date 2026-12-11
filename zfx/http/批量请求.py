from collections.abc import Iterable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from ..多线程.逐项获取执行结果 import 逐项获取执行结果
from .._HTTP传输 import 执行请求


def 批量请求(任务序列: Iterable[Mapping], *, 并发数: int = 4) -> Iterator[dict]:
    """同时处理多条 HTTP 请求，哪条先完成就先交付哪条；单项失败后可继续处理其他项。

    功能说明:
        同时处理多条 HTTP 请求，哪条先完成就先交付哪条；单项失败后可继续处理其他项。

    Args:
        任务序列 (Iterable[Mapping]): 由请求配置字典组成的可迭代对象，每项指定方法、网址及选项。
        并发数 (int): 同时在途的请求上限。

    Yields:
        dict: 每项含原输入序号、成功标志、结果和异常，按任务完成顺序交付。

    Notes:
        每个任务是字典，如 {"方法": "GET", "网址": 地址, "params": {"page": 2}}，
        接受 发送请求 的选项。任务之间相互独立；请勿传入会话或开启 stream。
        并发数是同时已提交但尚未交付的请求数量上限，默认 4。输入可以是生成器。

        惰性迭代器。每条记录含 序号（原始位置，从 0 开始）、成功、结果、异常。
        成功时结果是完整 Response；失败时异常保留网络或参数错误。输入生成器自身异常会抛出。
        大文件宜使用 下载文件。提前退出请使用 contextlib.closing 管理迭代器，关闭时会
        尝试取消排队请求并等待正在执行的请求结束。
    """
    if type(并发数) is not int or 并发数 < 1:
        raise ValueError("并发数必须是正整数")

    def 执行(任务):
        if not isinstance(任务, Mapping):
            raise TypeError("每条请求须为含方法、网址的字典")
        if 任务.get("会话") is not None or 任务.get("stream"):
            raise ValueError("批量请求按项独立执行并读取完整响应，请勿传入会话或开启 stream")
        return 执行请求(**任务)

    with ThreadPoolExecutor(max_workers=并发数) as 池:
        with closing(逐项获取执行结果(池, 执行, ((项,) for 项 in 任务序列), 最大在途数=并发数)) as 结果流:
            yield from 结果流


if __name__ == "__main__":
    import requests
    from unittest.mock import patch

    网址 = "https://example.invalid/book"
    读 = {"方法": "GET", "网址": 网址}
    样本 = requests.Response()
    样本.status_code, 样本._content = 200, b'{"count": 3}'
    with patch.object(requests, "request", return_value=样本):
        # 示例1：发送单项
        print([行["成功"] for 行 in 批量请求([读])])
        # 示例2：按输入序号认领两个任务的结果
        print(sorted(行["序号"] for 行 in 批量请求([读, 读], 并发数=2)))
        # 示例3：空任务清单
        print(list(批量请求([])))
        # 示例4：把参数错误保存在对应条目
        print([type(行["异常"]).__name__ for 行 in 批量请求([{"方法": "GET"}])])
        # 示例5：检查并发数
        try:
            list(批量请求([读], 并发数=0))
        except ValueError as 错误:
            print(错误)
        # 示例6：生成每页请求，只累加成功页面的图书数
        任务 = (dict(读, params={"page": 页}) for 页 in range(1, 4))
        合计 = 0
        for 行 in 批量请求(任务, 并发数=2):
            if 行["成功"]:
                合计 += 行["结果"].json()["count"]
            else:
                print("待复核的页码", 行["序号"] + 1, 行["异常"])
        print("图书数", 合计)

