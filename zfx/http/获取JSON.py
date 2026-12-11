from typing import Any

if not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.http"

from .._HTTP传输 import 执行请求


def 获取JSON(网址: str, **选项) -> Any:
    """使用 GET 读取网址，解析响应中的 JSON，返回字典、列表、数字或其他对应的 Python 值。

    功能说明:
        使用 GET 读取网址，解析响应中的 JSON，返回字典、列表、数字或其他对应的 Python 值。

    Args:
        网址 (str): 要请求的资源地址，包含 http:// 或 https://。
        **选项 (Any): 传给请求入口的关键字选项，例如 params、headers、会话或超时设置。

    Returns:
        dict | list | str | int | float | bool | None: JSON 的 null 返回 None。空响应和格式错误的 JSON 抛出 requests.exceptions.JSONDecodeError。
        连接失败、请求超时和 HTTP 状态错误向上抛出。函数读取完整响应并关闭它。

    Notes:
        网址为 HTTP 地址。查询参数通过 params 提供；其余选项同 发送请求。
    """
    with 执行请求("GET", 网址, **选项) as 响应:
        return 响应.json()


if __name__ == "__main__":
    import requests
    from unittest.mock import patch

    网址 = "https://example.invalid/catalog"
    响应 = requests.Response()
    响应.status_code = 200
    响应._content_consumed = True
    with patch.object(requests, "request", return_value=响应):
        # 示例1：读取对象
        响应._content = b'{"count": 3}'
        print(获取JSON(网址))
        # 示例2：传入查询参数
        响应._content = b'[1, 2]'
        print(获取JSON(网址, params={"page": 1}))
        # 示例3：读取空列表
        响应._content = b'[]'
        print(获取JSON(网址))
        # 示例4：识别 null
        响应._content = b'null'
        print(获取JSON(网址) is None)
        # 示例5：处理异常网页
        响应._content = b'<html>maintenance</html>'
        try:
            获取JSON(网址)
        except requests.exceptions.JSONDecodeError:
            print("服务器没有返回 JSON")
        # 示例6：按分类汇总页面中的书目销量
        响应._content = b'[{"sold": 5}, {"sold": 2}]'
        销量 = 获取JSON(网址, params={"category": "fiction"})
        print("总销量", sum(条目["sold"] for 条目 in 销量))

