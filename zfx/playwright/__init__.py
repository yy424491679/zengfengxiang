"""Playwright 同步浏览器操作，安装方式见项目 README 的可选依赖说明。

    from zfx import playwright
    结果 = playwright.初始化_普通模式()
    if 结果:
        try:
            页面 = 结果["页面"]
            页面.goto("about:blank")
        finally:
            playwright.关闭浏览器(结果)
"""

from .使用说明 import 使用说明 as 使用说明
from .关闭浏览器 import 关闭浏览器 as 关闭浏览器
from .初始化_普通模式 import 初始化_普通模式 as 初始化_普通模式
from .初始化_禁用图片 import 初始化_禁用图片 as 初始化_禁用图片
from .页面_元素是否存在 import 页面_元素是否存在 as 页面_元素是否存在
from .页面_删除元素 import 页面_删除元素 as 页面_删除元素
from .页面_删除元素子项 import 页面_删除元素子项 as 页面_删除元素子项
from .页面_取网页源码 import 页面_取网页源码 as 页面_取网页源码
from .页面_拦截资源 import 页面_拦截资源 as 页面_拦截资源
from .页面_按键 import 页面_按键 as 页面_按键
from .页面_点击元素 import 页面_点击元素 as 页面_点击元素
from .页面_点击按钮 import 页面_点击按钮 as 页面_点击按钮
from .页面_等待元素子项数量 import 页面_等待元素子项数量 as 页面_等待元素子项数量
from .页面_等待元素渲染完毕 import 页面_等待元素渲染完毕 as 页面_等待元素渲染完毕
from .页面_获取元素HTML import 页面_获取元素HTML as 页面_获取元素HTML
from .页面_获取元素列表 import 页面_获取元素列表 as 页面_获取元素列表
from .页面_获取元素子项数量 import 页面_获取元素子项数量 as 页面_获取元素子项数量
from .页面_获取元素文本 import 页面_获取元素文本 as 页面_获取元素文本
from .页面_访问网页 import 页面_访问网页 as 页面_访问网页
from .页面_输入文本 import 页面_输入文本 as 页面_输入文本
