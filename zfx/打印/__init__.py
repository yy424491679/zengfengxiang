"""控制台输出和交互。

格式化json 将排版结果打印到控制台，并用布尔值报告是否成功。打印并等待输入
先写出提示，再返回用户输入的字符串，直接回车得到空字符串，读取失败得到 None。
打印并退出会结束当前程序，调用前应保存需要保留的数据。
"""

from . import zprint as zprint
from .依次打印列表 import 依次打印列表 as 依次打印列表
from .依次打印列表_间隔 import 依次打印列表_间隔 as 依次打印列表_间隔
from .依次打印字典 import 依次打印字典 as 依次打印字典
from .倒计时 import 倒计时 as 倒计时
from .倒计时_不换行 import 倒计时_不换行 as 倒计时_不换行
from .分隔线 import 分隔线 as 分隔线
from .字典所有值层级路径 import 字典所有值层级路径 as 字典所有值层级路径
from .带分隔符打印 import 带分隔符打印 as 带分隔符打印
from .带标题打印列表 import 带标题打印列表 as 带标题打印列表
from .带标题打印字典 import 带标题打印字典 as 带标题打印字典
from .带索引打印列表 import 带索引打印列表 as 带索引打印列表
from .彩色打印 import 彩色打印 as 彩色打印
from .打印_调试_关闭 import 打印_调试_关闭 as 打印_调试_关闭
from .打印_调试_开启 import 打印_调试_开启 as 打印_调试_开启
from .打印_调试_强制打印 import 打印_调试_强制打印 as 打印_调试_强制打印
from .打印_调试_普通打印 import 打印_调试_普通打印 as 打印_调试_普通打印
from .打印变量信息 import 打印变量信息 as 打印变量信息
from .打印变量类型 import 打印变量类型 as 打印变量类型
from .打印后等待 import 打印后等待 as 打印后等待
from .打印带时间 import 打印带时间 as 打印带时间
from .打印并等待输入 import 打印并等待输入 as 打印并等待输入
from .打印并退出 import 打印并退出 as 打印并退出
from .打印数字序列 import 打印数字序列 as 打印数字序列
from .打印系统时间 import 打印系统时间 as 打印系统时间
from .打印系统时间_色 import 打印系统时间_色 as 打印系统时间_色
from .格式化json import 格式化json as 格式化json
from .格式化json_色 import 格式化json_色 as 格式化json_色
from .目录树 import 目录树 as 目录树
from .覆盖打印 import 覆盖打印 as 覆盖打印
from .调试输出 import 调试输出 as 调试输出
from .进度条 import 进度条 as 进度条
from .进度条_等待 import 进度条_等待 as 进度条_等待
