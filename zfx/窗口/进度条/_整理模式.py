from __future__ import annotations
from typing import Any, Optional


def _整理模式(模式: Any) -> Optional[str]:
    """把进度条模式转换成 Tk 的模式名称。

    功能说明:
        把进度条模式转换成 Tk 的模式名称，无法识别时返回 None。

    Args:
        模式 (Any): 进度条模式名称，如“确定”或“循环”。

    Returns:
        str | None: 返回 determinate 或 indeterminate，无法识别时返回 None。
    """
    文本 = str(模式).strip()
    if 文本 in {"确定", "determinate", ""}:
        return "determinate"
    if 文本 in {"循环", "indeterminate"}:
        return "indeterminate"
    return None


if __name__ == "__main__":
    # 示例1：查看常规结果
    print(_整理模式("确定"))

    # 示例2：换一种合法写法
    print(_整理模式("循环"))

    # 示例3：检查另一组输入
    print(_整理模式("indeterminate"))

    # 示例4：检查边界值
    print(_整理模式(""))

    # 示例5：检查特殊输入
    print(_整理模式("未知模式"))

    # 示例6：应用场景，整理界面配置
    场景 = {"复制文件":"确定","等待连接":"循环"}
    print({任务: _整理模式(模式) for 任务, 模式 in 场景.items()})
