import requests


def 取GitHub_API信息() -> dict | None:
    """获取 GitHub 公共 API 根端点信息。

    功能说明:
        获取 GitHub 公共 API 根端点信息。

    Returns:
        dict | None:
            - 成功时返回 GitHub API 根端点的 JSON 信息。
            - 请求失败或异常时返回 None。

    Notes:
        访问 GitHub 官方公共接口:
            https://api.github.com
        该接口为 GitHub REST API 的根端点，无需认证即可访问。
        返回内容为 JSON 格式，包含以下主要字段:
            - current_user_url: 当前用户接口地址。
            - current_user_authorizations_html_url: 授权页面地址。
            - authorizations_url: 授权接口。
            - code_search_url / commit_search_url: 搜索相关接口。
            - repository_url / issues_url / gists_url: 各资源接口模板。
            - rate_limit_url: 当前速率限制查询地址。
            - emojis_url / events_url: 其他公共资源。
        可用于检测 GitHub 网络连通性、API 状态或版本信息。
        若请求失败或返回异常，函数返回 None。
    """
    url = "https://api.github.com"
    try:
        响应对象 = requests.get(url, timeout=5)
        if 响应对象.status_code == 200:
            return 响应对象.json()
        return None
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 所有响应均在本机生成。
    响应 = Mock(status_code=200, text="")
    响应.json.return_value = {"repository_url": "https://api.example.org/repos/{owner}/{repo}"}

    # 示例1：读取模拟服务记录
    with patch("requests.get", return_value=响应):
        print(取GitHub_API信息())

    # 示例2：查看请求使用的超时与网址
    with patch("requests.get", return_value=响应) as 请求:
        取GitHub_API信息()
        print(请求.call_args)

    # 示例3：服务返回限流状态
    with patch("requests.get", return_value=Mock(status_code=429)):
        print(取GitHub_API信息())

    # 示例4：网络读取超时
    with patch("requests.get", side_effect=TimeoutError("读取超时")):
        print(取GitHub_API信息())

    # 示例5：服务返回空对象
    空响应 = Mock(status_code=200)
    空响应.json.return_value = {}
    with patch("requests.get", return_value=空响应):
        print(取GitHub_API信息())

    # 示例6：根据返回数据制作状态摘要
    with patch("requests.get", return_value=响应):
        结果 = 取GitHub_API信息()
        print(结果.get("repository_url") if isinstance(结果, dict) else "服务未返回数据")
