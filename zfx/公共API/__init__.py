"""网络连通性和公开服务查询。

接口可能受到超时、限流或服务端字段调整的影响。取 HTTP 回显成功时可得到
`{"origin": "203.0.113.10", "args": {}}` 这样的字典，具体字段由服务端返回。
先判断结果是否为 None，再用 get 读取可选字段。网络是否通畅返回布尔值，
仅表示给定主机和端口的 TCP 连接结果。
"""

from .取Cloudflare节点访问信息 import 取Cloudflare节点访问信息 as 取Cloudflare节点访问信息
from .取DNS解析结果_Google import 取DNS解析结果_Google as 取DNS解析结果_Google
from .取GitHub_API信息 import 取GitHub_API信息 as 取GitHub_API信息
from .取HTTP请求回显_HTTPBin import 取HTTP请求回显_HTTPBin as 取HTTP请求回显_HTTPBin
from .取IP信息_ipinfo import 取IP信息_ipinfo as 取IP信息_ipinfo
from .取公网IP_Amazon import 取公网IP_Amazon as 取公网IP_Amazon
from .取随机个人档案_RandomUser import 取随机个人档案_RandomUser as 取随机个人档案_RandomUser
from .测试Google可访问性 import 测试Google可访问性 as 测试Google可访问性
from .网络是否通畅 import 网络是否通畅 as 网络是否通畅
