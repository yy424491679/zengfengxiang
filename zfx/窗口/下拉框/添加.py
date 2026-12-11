from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Any, Optional, Sequence


def 添加(
    父容器: Any,
    选项列表: Sequence[Any],
    默认选项: Optional[Any] = None,
    *,
    宽度: int = 20,
    是否只读: bool = True,
    是否自动布局: bool = True,
) -> Optional[ttk.Combobox]:
    """在窗口或其他容器里面添加一个下拉框。

    功能说明:
        在窗口或其他容器里面添加一个下拉框，让用户可以从多个选项中选择一个内容。

    Args:
        父容器 (tk.Misc): 下拉框要放到哪里，一般传入窗口对象、Frame对象等。
        选项列表 (Sequence[Any]): 下拉框里面要显示的选项，例如 ["男", "女", "未知"]。
        默认选项 (Any | None): 下拉框默认显示哪个选项。
            如果不传，会默认选择选项列表中的第一个。
        宽度 (int): 下拉框的显示宽度。 默认值为 20。
        是否只读 (bool): True 表示只能从列表中选择，不能自己输入。
            False 表示可以自己输入内容。 默认值为 True。
        是否自动布局 (bool): True 表示函数内部自动调用 pack() 显示出来。
            False 表示只创建控件，位置由你自己安排。 默认值为 True。

    Returns:
        ttk.Combobox | None: 添加成功返回下拉框对象。添加失败返回 None。
    """
    try:
        选项 = [str(选项) for 选项 in 选项列表]
        if not 选项:
            return None

        状态 = "readonly" if 是否只读 else "normal"
        下拉框 = ttk.Combobox(父容器, values=选项, width=宽度, state=状态)

        if 默认选项 is None:
            下拉框.set(选项[0])
        else:
            下拉框.set(str(默认选项))

        if 是否自动布局:
            下拉框.pack(padx=5, pady=5)

        return 下拉框
    except Exception:
        return None


if __name__ == "__main__":
    from zfx.窗口 import 下拉框 as 下拉框模块, 信息框 as 信息框模块, 列表框 as 列表框模块, 复选框 as 复选框模块, 多行文本框 as 多行文本框模块, 子窗口 as 子窗口模块, 按钮 as 按钮模块, 控件 as 控件模块, 文件 as 文件模块, 标签 as 标签模块, 父窗口 as 父窗口模块, 目录 as 目录模块, 输入框 as 输入框模块
    # ===== 示例1：基础用法，添加一个普通下拉框 =====
    窗口1 = 父窗口模块.创建("示例1", "300x180")
    下拉框模块.添加(窗口1, ["苹果", "香蕉", "橘子"])
    # 父窗口模块.启动(窗口1)

    # ===== 示例2：指定默认选项 =====
    窗口2 = 父窗口模块.创建("示例2", "300x180")
    下拉框模块.添加(窗口2, ["北京", "上海", "广州"], 默认选项="上海")
    # 父窗口模块.启动(窗口2)

    # ===== 示例3：允许用户自己输入内容 =====
    窗口3 = 父窗口模块.创建("示例3", "300x180")
    下拉框模块.添加(窗口3, ["Python", "JavaScript", "Go"], 是否只读=False)
    # 父窗口模块.启动(窗口3)

    # ===== 示例4：边界情况，空选项列表会返回 None =====
    窗口4 = 父窗口模块.创建("示例4", "300x180")
    结果4 = 下拉框模块.添加(窗口4, [])
    print(结果4)

    # ===== 示例5：异常情况，父容器无效会返回 None =====
    结果5 = 下拉框模块.添加(object(), ["A", "B", "C"])
    print(结果5)

    # ===== 示例6：稍复杂场景，城市选择窗口 =====
    窗口6 = 父窗口模块.创建("城市选择", "360x220")
    tk.Label(窗口6, text="请选择发货城市：").pack(pady=8)
    城市下拉框 = 下拉框模块.添加(窗口6, ["深圳", "杭州", "成都", "武汉"], 默认选项="杭州")

    def 提交城市():
        print("选择的城市：", 城市下拉框.get())

    tk.Button(窗口6, text="提交", command=提交城市).pack(pady=8)
    # 父窗口模块.启动(窗口6)
