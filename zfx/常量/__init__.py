"""按用途组织的命名常量，可从具体子模块导入。

例如 `from zfx.常量.单位换算 import 字节每MB`，得到 1048576。
颜色、HTTP 状态码、键盘代码和日期格式分别放在对应的子模块中。
"""

from . import HTTP状态码 as HTTP状态码
from . import 化学 as 化学
from . import 单位换算 as 单位换算
from . import 国家代码 as 国家代码
from . import 对齐方式 as 对齐方式
from . import 数学 as 数学
from . import 文件 as 文件
from . import 日期时间格式 as 日期时间格式
from . import 时间 as 时间
from . import 网络 as 网络
from . import 语言代码 as 语言代码
from . import 货币代码 as 货币代码
from . import 键盘代码 as 键盘代码
from . import 颜色RGB as 颜色RGB
from . import 颜色十六进制 as 颜色十六进制
