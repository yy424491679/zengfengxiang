from __future__ import annotations

from pathlib import Path
from typing import Any
import tkinter as tk


def 设置图片(按钮对象: Any, 图片路径: str, *, 是否保留文字: bool = True, 图片位置: str = "左") -> bool:
    """给按钮设置图片。

    功能说明:
        给按钮设置图片，适合制作带图标的保存、打开、删除等按钮。

    Args:
        按钮对象 (tk.Button): 由 按钮.添加() 创建出来的按钮对象。
        图片路径 (str): 图片文件路径，tkinter 常见支持 .png、.gif、.ppm、.pgm。
        是否保留文字 (bool): True 表示图片和文字一起显示，False 表示只显示图片。 默认值为 True。
        图片位置 (str): 图片相对文字的位置，可写 "左"、"右"、"上"、"下"。 默认值为 '左'。

    Returns:
        bool: 设置成功返回 True，图片不存在或设置失败返回 False。
    """
    try:
        路径 = Path(图片路径)
        if not 路径.exists():
            return False
        图片对象 = tk.PhotoImage(file=str(路径))
        位置映射 = {"左": "left", "右": "right", "上": "top", "下": "bottom"}
        compound = 位置映射.get(str(图片位置), "left")
        按钮对象._zfx_图片对象 = 图片对象
        if 是否保留文字:
            按钮对象.configure(image=图片对象, compound=compound)
        else:
            按钮对象.configure(image=图片对象, text="", compound="none")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    from zfx.窗口 import 按钮 as 按钮模块, 父窗口 as 父窗口模块

    # ===== 示例1：设置 PNG 图片 =====
    窗口 = 父窗口模块.创建("示例1", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    print("结果:", 按钮模块.设置图片(按钮, r"C:\图标\save.png"))
    窗口.destroy()

    # ===== 示例2：只显示图片不显示文字 =====
    窗口 = 父窗口模块.创建("示例2", "320x220")
    按钮 = 按钮模块.添加(窗口, "保存")
    print("结果:", 按钮模块.设置图片(按钮, r"C:\图标\save.png", 是否保留文字=False))
    窗口.destroy()

    # ===== 示例3：图片显示在文字上方 =====
    窗口 = 父窗口模块.创建("示例3", "320x220")
    按钮 = 按钮模块.添加(窗口, "打开")
    print("结果:", 按钮模块.设置图片(按钮, r"C:\图标\open.png", 图片位置="上"))
    窗口.destroy()

    # ===== 示例4：图片路径不存在返回 False =====
    窗口 = 父窗口模块.创建("示例4", "320x220")
    按钮 = 按钮模块.添加(窗口, "按钮")
    print("结果:", 按钮模块.设置图片(按钮, r"C:\不存在\图标.png"))
    窗口.destroy()

    # ===== 示例5：异常情况，按钮对象无效返回 False =====
    print("结果:", 按钮模块.设置图片(None, r"C:\图标\save.png"))

    # ===== 示例6：应用场景-给工具栏按钮设置图标 =====
    窗口 = 父窗口模块.创建("工具栏", "360x220")
    保存按钮 = 按钮模块.添加(窗口, "保存")
    设置结果 = 按钮模块.设置图片(保存按钮, r"C:\图标\save.png", 图片位置="左")
    print("图片设置结果:", 设置结果)
    窗口.destroy()
