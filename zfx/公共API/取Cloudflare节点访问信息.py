import requests


def 取Cloudflare节点访问信息() -> str | None:
    """获取 Cloudflare 边缘节点返回的访问信息原文。

    功能说明:
        获取 Cloudflare 边缘节点返回的访问信息原文。

    Returns:
        str | None:
            - 成功时返回接口原文字符串。
            - 请求失败或发生异常时返回 None。

    Notes:
        访问 Cloudflare 官方公共接口 `https://www.cloudflare.com/cdn-cgi/trace`，
        并返回其原始响应内容（纯文本形式）。
        该接口包含客户端 IP、访问节点地区、时间戳、TLS 协议版本等信息。
        本函数不进行任何解析或格式化，仅返回完整原文字符串。
    """
    url = "https://www.cloudflare.com/cdn-cgi/trace"
    try:
        响应对象 = requests.get(url, timeout=5)
        if 响应对象.status_code == 200:
            return 响应对象.text
        return None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 所有响应均在本机生成。
    响应 = Mock(status_code=200, text="colo=HKG\nip=192.0.2.8\n")

    # 示例1：打印线路信息
    with patch("requests.get", return_value=响应):
        print(取Cloudflare节点访问信息())

    # 示例2：查看请求使用的超时与网址
    with patch("requests.get", return_value=响应) as 请求:
        取Cloudflare节点访问信息()
        print(请求.call_args)

    # 示例3：服务返回限流状态
    with patch("requests.get", return_value=Mock(status_code=429)):
        print(取Cloudflare节点访问信息())

    # 示例4：网络读取超时
    with patch("requests.get", side_effect=TimeoutError("读取超时")):
        print(取Cloudflare节点访问信息())

    # 示例5：收到空响应体
    with patch("requests.get", return_value=Mock(status_code=200, text="")):
        print(取Cloudflare节点访问信息())

    # 示例6：根据返回数据制作状态摘要
    with patch("requests.get", return_value=响应):
        结果 = 取Cloudflare节点访问信息()
        节点 = dict(行.split("=", 1) for 行 in (结果 or "").splitlines() if "=" in 行)
        print(节点.get("colo", "未知"))
