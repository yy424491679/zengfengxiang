from __future__ import annotations

import base64
import math
from pathlib import Path
from tempfile import gettempdir
from typing import Any
import tkinter as tk


支持的图片后缀 = {".png", ".gif", ".pgm", ".ppm"}


if __package__:
    from ._创建示例GIF图片文件 import _创建示例GIF图片文件
    from ._刷新背景图片布局 import _刷新背景图片布局
    from ._启动后再次刷新 import _启动后再次刷新
    from ._执行延迟刷新 import _执行延迟刷新
    from ._拉伸图片到指定大小 import _拉伸图片到指定大小
    from ._清理旧背景图片 import _清理旧背景图片
    from ._窗口大小变化时刷新 import _窗口大小变化时刷新
    from ._获取拉伸后的缓存图片 import _获取拉伸后的缓存图片
    from ._规范化显示方式 import _规范化显示方式
    from ._计算摆放位置 import _计算摆放位置
    from ._请求刷新背景图片布局 import _请求刷新背景图片布局
else:
    from _创建示例GIF图片文件 import _创建示例GIF图片文件
    from _刷新背景图片布局 import _刷新背景图片布局
    from _启动后再次刷新 import _启动后再次刷新
    from _执行延迟刷新 import _执行延迟刷新
    from _拉伸图片到指定大小 import _拉伸图片到指定大小
    from _清理旧背景图片 import _清理旧背景图片
    from _窗口大小变化时刷新 import _窗口大小变化时刷新
    from _获取拉伸后的缓存图片 import _获取拉伸后的缓存图片
    from _规范化显示方式 import _规范化显示方式
    from _计算摆放位置 import _计算摆放位置
    from _请求刷新背景图片布局 import _请求刷新背景图片布局


def 设置背景图片(窗口对象: Any, 图片路径: Any, 显示方式: str = "拉伸") -> bool:
    """给父窗口设置背景图片。

    功能说明:
        - 这个函数用于给父窗口添加背景图片。
        - 适合做欢迎页、封面页、主题界面等带背景图的窗口。
        - 为了稳定优先，只使用 tkinter 官方稳支持的图片格式。
        - 当前只支持 png、gif、pgm、ppm。
        - jpg、jpeg、bmp、webp 等格式这里不处理，传入后会直接返回 False。
        - 如果图片路径无效、格式不正确或读取失败，不会报错，窗口会继续保持原来的背景颜色或系统默认背景。

    参数
        窗口对象: 父窗口.创建() 返回的窗口对象。
        图片路径: 图片文件路径。
        显示方式 (str): 图片展示方式。常用可写 "拉伸"、"居中"、"左上"。
            - 拉伸：把图片缩放到和窗口一样大小。
            - 居中：保持原图大小，显示在窗口中央。
            - 左上：保持原图大小，显示在窗口左上角。

    返回值
        设置成功返回 True；如果图片不存在、格式不支持、读取失败或窗口对象无效，则返回 False。

    使用说明
        - 图片会显示在窗口底层，后面添加的控件仍然可以正常显示在上面。
        - 这个函数不会修改父窗口.创建() 的调用方式，需要时单独调用即可。
    """
    try:
        if 窗口对象 is None:
            return False

        _清理旧背景图片(窗口对象)

        路径对象 = Path(str(图片路径)).expanduser()
        if not 路径对象.is_file():
            return False
        if 路径对象.suffix.lower() not in 支持的图片后缀:
            return False

        规范显示方式 = _规范化显示方式(显示方式)
        原图 = tk.PhotoImage(file=str(路径对象))

        背景颜色 = str(窗口对象.cget("bg"))
        背景标签 = tk.Label(
            窗口对象,
            bg=背景颜色,
            bd=0,
            highlightthickness=0,
            anchor="nw",
        )
        背景标签.lower()

        窗口对象._zfx_背景图片标签 = 背景标签
        窗口对象._zfx_背景图片路径 = str(路径对象)
        窗口对象._zfx_背景图片原图 = 原图
        窗口对象._zfx_背景图片显示方式 = 规范显示方式
        窗口对象._zfx_背景图片缓存 = {}
        窗口对象._zfx_背景图片最后窗口大小 = None
        窗口对象._zfx_背景图片待刷新大小 = None
        窗口对象._zfx_背景图片刷新任务 = None
        窗口对象._zfx_背景图片启动刷新任务 = None

        绑定编号 = 窗口对象.bind(
            "<Configure>",
            lambda 事件: _窗口大小变化时刷新(事件, 窗口对象),
            add="+",
        )
        窗口对象._zfx_背景图片配置绑定编号 = 绑定编号

        窗口对象.update_idletasks()
        初始大小 = (
            max(int(窗口对象.winfo_width()), 1),
            max(int(窗口对象.winfo_height()), 1),
        )
        _请求刷新背景图片布局(窗口对象, 初始大小)
        窗口对象._zfx_背景图片启动刷新任务 = 窗口对象.after_idle(
            lambda: _启动后再次刷新(窗口对象)
        )
        return True
    except Exception:
        try:
            _清理旧背景图片(窗口对象)
        except Exception:
            pass
        return False


if __name__ == "__main__":
    import sys

    项目根目录 = Path(__file__).resolve().parents[3]
    if str(项目根目录) not in sys.path:
        sys.path.insert(0, str(项目根目录))

    from zfx.窗口 import 父窗口 as 父窗口模块

    print("===== 示例1：设置一个有效的 gif 背景图片，默认拉伸 =====")
    GIF图片路径 = _创建示例GIF图片文件()
    窗口 = 父窗口模块.创建("示例1", "320x220", 背景颜色="#f5f5f5")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径))
    if 窗口:
        _清理旧背景图片(窗口)
        窗口.destroy()

    print("\n===== 示例2：使用居中方式显示图片 =====")
    窗口 = 父窗口模块.创建("示例2", "320x220", 背景颜色="white")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "居中"))
    if 窗口:
        _清理旧背景图片(窗口)
        窗口.destroy()

    print("\n===== 示例3：使用左上方式显示图片 =====")
    窗口 = 父窗口模块.创建("示例3", "320x220", 背景颜色="#e8f5ff")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "左上"))
    if 窗口:
        _清理旧背景图片(窗口)
        窗口.destroy()

    print("\n===== 示例4：图片不存在时不会报错 =====")
    窗口 = 父窗口模块.创建("示例4", "320x220", 背景颜色="#e8f5ff")
    print("结果:", 父窗口模块.设置背景图片(窗口, r"C:\不存在的背景图.png"))
    if 窗口:
        _清理旧背景图片(窗口)
        窗口.destroy()

    print("\n===== 示例5：jpg 不在稳定支持范围内，会返回 False =====")
    窗口 = 父窗口模块.创建("示例5", "320x220", 背景颜色="white")
    print("结果:", 父窗口模块.设置背景图片(窗口, r"C:\test.jpg"))
    if 窗口:
        _清理旧背景图片(窗口)
        窗口.destroy()

    print("\n===== 示例6：应用场景-欢迎窗口使用居中背景图 =====")
    窗口 = 父窗口模块.创建("欢迎", "360x240", 背景颜色="#f5f5f5")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "居中"))
    if 窗口:
        tk.Label(窗口, text="欢迎使用工具", bg="#ffffff").pack(pady=30)
        _清理旧背景图片(窗口)
        窗口.destroy()
