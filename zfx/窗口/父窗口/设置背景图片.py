from __future__ import annotations

import base64
import math
from pathlib import Path
from tempfile import gettempdir
from typing import Any
import tkinter as tk


支持的图片后缀 = {".png", ".gif", ".pgm", ".ppm"}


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


def _规范化显示方式(显示方式: Any) -> str:
    文本 = str(显示方式).strip()
    if 文本 in {"居中", "原图居中", "center"}:
        return "居中"
    if 文本 in {"左上", "原图", "默认", "nw", "top-left"}:
        return "左上"
    return "拉伸"


def _窗口大小变化时刷新(事件: Any, 窗口对象: Any) -> None:
    try:
        if getattr(事件, "widget", None) is not 窗口对象:
            return

        当前大小 = (max(int(getattr(事件, "width", 1)), 1), max(int(getattr(事件, "height", 1)), 1))
        最后大小 = getattr(窗口对象, "_zfx_背景图片最后窗口大小", None)
        if 当前大小 == 最后大小:
            return

        _请求刷新背景图片布局(窗口对象, 当前大小)
    except Exception:
        pass


def _启动后再次刷新(窗口对象: Any) -> None:
    try:
        窗口对象._zfx_背景图片启动刷新任务 = None
        当前大小 = (
            max(int(窗口对象.winfo_width()), 1),
            max(int(窗口对象.winfo_height()), 1),
        )
        _请求刷新背景图片布局(窗口对象, 当前大小)
    except Exception:
        pass


def _请求刷新背景图片布局(窗口对象: Any, 窗口大小: tuple[int, int]) -> None:
    try:
        窗口对象._zfx_背景图片待刷新大小 = 窗口大小

        旧任务 = getattr(窗口对象, "_zfx_背景图片刷新任务", None)
        if 旧任务:
            try:
                窗口对象.after_cancel(旧任务)
            except Exception:
                pass

        新任务 = 窗口对象.after(16, lambda: _执行延迟刷新(窗口对象))
        窗口对象._zfx_背景图片刷新任务 = 新任务
    except Exception:
        pass


def _执行延迟刷新(窗口对象: Any) -> None:
    try:
        窗口对象._zfx_背景图片刷新任务 = None
        _刷新背景图片布局(窗口对象)
    except Exception:
        pass


def _刷新背景图片布局(窗口对象: Any) -> None:
    try:
        背景标签 = getattr(窗口对象, "_zfx_背景图片标签", None)
        原图 = getattr(窗口对象, "_zfx_背景图片原图", None)
        显示方式 = getattr(窗口对象, "_zfx_背景图片显示方式", "拉伸")
        if 背景标签 is None or 原图 is None:
            return

        待刷新大小 = getattr(窗口对象, "_zfx_背景图片待刷新大小", None)
        if isinstance(待刷新大小, tuple) and len(待刷新大小) == 2:
            窗口宽度 = max(int(待刷新大小[0]), 1)
            窗口高度 = max(int(待刷新大小[1]), 1)
        else:
            窗口宽度 = max(int(窗口对象.winfo_width()), 1)
            窗口高度 = max(int(窗口对象.winfo_height()), 1)

        图片宽度 = int(原图.width())
        图片高度 = int(原图.height())

        if 显示方式 == "拉伸":
            显示图片 = _获取拉伸后的缓存图片(窗口对象, 原图, 窗口宽度, 窗口高度)
            背景标签.place(x=0, y=0, width=窗口宽度, height=窗口高度)
        else:
            显示图片 = 原图
            左侧位置, 顶部位置 = _计算摆放位置(显示方式, 窗口宽度, 窗口高度, 图片宽度, 图片高度)
            背景标签.place(x=左侧位置, y=顶部位置, width=图片宽度, height=图片高度)

        背景标签.configure(image=显示图片)
        背景标签.image = 显示图片
        背景标签.lower()
        窗口对象._zfx_背景图片最后窗口大小 = (窗口宽度, 窗口高度)
        窗口对象._zfx_背景图片待刷新大小 = None
    except Exception:
        pass


def _获取拉伸后的缓存图片(窗口对象: Any, 原图: tk.PhotoImage, 目标宽度: int, 目标高度: int) -> tk.PhotoImage:
    缓存 = getattr(窗口对象, "_zfx_背景图片缓存", None)
    if not isinstance(缓存, dict):
        缓存 = {}
        窗口对象._zfx_背景图片缓存 = 缓存

    缓存键 = (目标宽度, 目标高度)
    if 缓存键 in 缓存:
        return 缓存[缓存键]

    显示图片 = _拉伸图片到指定大小(原图, 目标宽度, 目标高度)
    缓存[缓存键] = 显示图片

    if len(缓存) > 4:
        保留键 = {缓存键}
        for 旧键 in list(缓存.keys()):
            if 旧键 not in 保留键:
                del 缓存[旧键]
    return 显示图片


def _拉伸图片到指定大小(原图: tk.PhotoImage, 目标宽度: int, 目标高度: int) -> tk.PhotoImage:
    原宽度 = max(int(原图.width()), 1)
    原高度 = max(int(原图.height()), 1)
    目标宽度 = max(int(目标宽度), 1)
    目标高度 = max(int(目标高度), 1)

    if 原宽度 == 目标宽度 and 原高度 == 目标高度:
        return 原图

    处理中图片 = 原图

    if 目标宽度 < 原宽度 or 目标高度 < 原高度:
        预缩小倍数X = max(math.ceil(原宽度 / 目标宽度), 1)
        预缩小倍数Y = max(math.ceil(原高度 / 目标高度), 1)
        if 预缩小倍数X > 1 or 预缩小倍数Y > 1:
            处理中图片 = 处理中图片.subsample(预缩小倍数X, 预缩小倍数Y)

    当前宽度 = max(int(处理中图片.width()), 1)
    当前高度 = max(int(处理中图片.height()), 1)

    宽度公约数 = math.gcd(当前宽度, 目标宽度)
    高度公约数 = math.gcd(当前高度, 目标高度)

    横向放大倍数 = max(目标宽度 // 宽度公约数, 1)
    纵向放大倍数 = max(目标高度 // 高度公约数, 1)
    横向缩小倍数 = max(当前宽度 // 宽度公约数, 1)
    纵向缩小倍数 = max(当前高度 // 高度公约数, 1)

    return 处理中图片.zoom(横向放大倍数, 纵向放大倍数).subsample(横向缩小倍数, 纵向缩小倍数)


def _计算摆放位置(显示方式: str, 窗口宽度: int, 窗口高度: int, 图片宽度: int, 图片高度: int) -> tuple[int, int]:
    if 显示方式 == "居中":
        return max((窗口宽度 - 图片宽度) // 2, 0), max((窗口高度 - 图片高度) // 2, 0)
    return 0, 0


def _清理旧背景图片(窗口对象: Any) -> None:
    try:
        绑定编号 = getattr(窗口对象, "_zfx_背景图片配置绑定编号", None)
        if 绑定编号:
            窗口对象.unbind("<Configure>", 绑定编号)
    except Exception:
        pass

    try:
        刷新任务 = getattr(窗口对象, "_zfx_背景图片刷新任务", None)
        if 刷新任务:
            窗口对象.after_cancel(刷新任务)
    except Exception:
        pass

    try:
        启动刷新任务 = getattr(窗口对象, "_zfx_背景图片启动刷新任务", None)
        if 启动刷新任务:
            窗口对象.after_cancel(启动刷新任务)
    except Exception:
        pass

    背景标签 = getattr(窗口对象, "_zfx_背景图片标签", None)
    if 背景标签 is not None:
        try:
            背景标签.destroy()
        except Exception:
            pass

    for 属性名 in (
        "_zfx_背景图片原图",
        "_zfx_背景图片标签",
        "_zfx_背景图片路径",
        "_zfx_背景图片显示方式",
        "_zfx_背景图片缓存",
        "_zfx_背景图片配置绑定编号",
        "_zfx_背景图片最后窗口大小",
        "_zfx_背景图片待刷新大小",
        "_zfx_背景图片刷新任务",
        "_zfx_背景图片启动刷新任务",
    ):
        try:
            if hasattr(窗口对象, 属性名):
                delattr(窗口对象, 属性名)
        except Exception:
            pass


def _创建示例GIF图片文件() -> str:
    图片路径 = Path(gettempdir()) / "zfx_父窗口_背景示例.gif"
    图片数据 = "R0lGODdhAQABAIAAAP///////ywAAAAAAQABAAACAkQBADs="
    图片路径.write_bytes(base64.b64decode(图片数据))
    return str(图片路径)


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
        窗口.destroy()

    print("\n===== 示例2：使用居中方式显示图片 =====")
    窗口 = 父窗口模块.创建("示例2", "320x220", 背景颜色="white")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "居中"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例3：使用左上方式显示图片 =====")
    窗口 = 父窗口模块.创建("示例3", "320x220", 背景颜色="#e8f5ff")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "左上"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例4：图片不存在时不会报错 =====")
    窗口 = 父窗口模块.创建("示例4", "320x220", 背景颜色="#e8f5ff")
    print("结果:", 父窗口模块.设置背景图片(窗口, r"C:\不存在的背景图.png"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例5：jpg 不在稳定支持范围内，会返回 False =====")
    窗口 = 父窗口模块.创建("示例5", "320x220", 背景颜色="white")
    print("结果:", 父窗口模块.设置背景图片(窗口, r"C:\test.jpg"))
    if 窗口:
        窗口.destroy()

    print("\n===== 示例6：应用场景-欢迎窗口使用居中背景图 =====")
    窗口 = 父窗口模块.创建("欢迎", "360x240", 背景颜色="#f5f5f5")
    print("结果:", 父窗口模块.设置背景图片(窗口, GIF图片路径, "居中"))
    if 窗口:
        tk.Label(窗口, text="欢迎使用工具", bg="#ffffff").pack(pady=30)
        窗口.destroy()
