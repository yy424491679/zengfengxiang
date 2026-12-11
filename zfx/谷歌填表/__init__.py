"""通过 Selenium 操作 Chrome。普通模式接收浏览器和驱动程序的路径。

    from zfx import 谷歌填表
    驱动器 = 谷歌填表.初始化_普通模式(浏览器路径, 驱动器路径)
    if 驱动器:
        try:
            元素 = 谷歌填表.等待元素出现(驱动器, "CSS_SELECTOR", "body", 超时时间=5)
        finally:
            谷歌填表.关闭浏览器(驱动器)

等待元素出现的超时时间以秒计，失败返回 None。
"""

from .totp_生成验证码 import totp_生成验证码 as totp_生成验证码
from .UTF8编码 import UTF8编码 as UTF8编码
from .UTF8解码 import UTF8解码 as UTF8解码
from .关闭当前标签页 import 关闭当前标签页 as 关闭当前标签页
from .关闭浏览器 import 关闭浏览器 as 关闭浏览器
from .切换标签页 import 切换标签页 as 切换标签页
from .初始化_专家模式 import 初始化_专家模式 as 初始化_专家模式
from .初始化_专家模式V2 import 初始化_专家模式V2 as 初始化_专家模式V2
from .初始化_普通模式 import 初始化_普通模式 as 初始化_普通模式
from .初始化_普通模式V2 import 初始化_普通模式V2 as 初始化_普通模式V2
from .初始化_禁用图片 import 初始化_禁用图片 as 初始化_禁用图片
from .初始化_禁用图片V2 import 初始化_禁用图片V2 as 初始化_禁用图片V2
from .删除元素 import 删除元素 as 删除元素
from .删除所有Cookies import 删除所有Cookies as 删除所有Cookies
from .判断页面是否加载完毕 import 判断页面是否加载完毕 as 判断页面是否加载完毕
from .刷新页面 import 刷新页面 as 刷新页面
from .取当前页面标题 import 取当前页面标题 as 取当前页面标题
from .取当前页面网址 import 取当前页面网址 as 取当前页面网址
from .取网页源码 import 取网页源码 as 取网页源码
from .屏蔽_网页资源_全部 import 屏蔽_网页资源_全部 as 屏蔽_网页资源_全部
from .屏蔽_网页资源_图标 import 屏蔽_网页资源_图标 as 屏蔽_网页资源_图标
from .屏蔽_网页资源_图片 import 屏蔽_网页资源_图片 as 屏蔽_网页资源_图片
from .屏蔽_网页资源_字体 import 屏蔽_网页资源_字体 as 屏蔽_网页资源_字体
from .屏蔽_网页资源_自定义 import 屏蔽_网页资源_自定义 as 屏蔽_网页资源_自定义
from .屏蔽_网页资源_视频 import 屏蔽_网页资源_视频 as 屏蔽_网页资源_视频
from .截图并保存 import 截图并保存 as 截图并保存
from .新建空白页 import 新建空白页 as 新建空白页
from .滚动到元素所在处 import 滚动到元素所在处 as 滚动到元素所在处
from .滚动到页面底部 import 滚动到页面底部 as 滚动到页面底部
from .滚动指定像素 import 滚动指定像素 as 滚动指定像素
from .点击元素 import 点击元素 as 点击元素
from .生成随机ChromeUA import 生成随机ChromeUA as 生成随机ChromeUA
from .等待任意元素可点击 import 等待任意元素可点击 as 等待任意元素可点击
from .等待元素出现 import 等待元素出现 as 等待元素出现
from .等待元素可点击 import 等待元素可点击 as 等待元素可点击
from .等待元素可点击_快速 import 等待元素可点击_快速 as 等待元素可点击_快速
from .等待元素可见 import 等待元素可见 as 等待元素可见
from .获取Cookies import 获取Cookies as 获取Cookies
from .访问网页 import 访问网页 as 访问网页
from .输入文本 import 输入文本 as 输入文本
from .输入文本_逐字 import 输入文本_逐字 as 输入文本_逐字
from .键盘单击 import 键盘单击 as 键盘单击
from .隐藏滚动条 import 隐藏滚动条 as 隐藏滚动条
