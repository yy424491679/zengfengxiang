from __future__ import annotations

if __name__ == "__main__" and not __package__:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "zfx.系统"

# 保留旧版脚本可以从本模块导入的辅助名称。
import hashlib
import uuid
from typing import List, Optional

try:
    import winreg
except Exception:
    winreg = None
from ._win_取_machine_guid import _win_取_machine_guid
from ._取_mac_十六进制 import _取_mac_十六进制


def 获取机器码(长度: int = 16, 分组: int = 0) -> Optional[str]:
    """获取当前计算机的短机器码。

    功能说明:
        - 这个函数用于根据当前电脑的一些稳定特征，生成一段较短的机器码字符串。
        - 它优先读取 Windows 的 ``MachineGuid``，再结合 MAC 地址做哈希，尽量兼顾“稳定”和“区分度”。
        - 它适合做设备登记、授权标识、安装实例识别这类场景；如果获取失败则返回 ``None``。

    Args:
        长度 (int): 生成结果的总长度，必须是大于 0 的整数。
        分组 (int): 是否按固定长度加连字符分组显示，``0`` 表示不分组。

    Returns:
        Optional[str]: 成功时返回机器码字符串；失败时返回 ``None``。
    """
    try:
        if not isinstance(长度, int) or 长度 <= 0:
            return None
        if not isinstance(分组, int) or 分组 < 0:
            return None

        machine_guid = _win_取_machine_guid() or ""
        mac地址 = _取_mac_十六进制() or ""

        原始特征: List[str] = []
        if machine_guid:
            原始特征.append(f"GUID={machine_guid}")
        if mac地址:
            原始特征.append(f"MAC={mac地址}")

        if not 原始特征:
            return None

        原文 = "|".join(原始特征).lower().strip()
        摘要 = hashlib.sha256(原文.encode("utf-8", errors="ignore")).hexdigest().upper()
        结果 = 摘要[:长度]

        if 分组 > 0:
            结果 = "-".join(结果[i:i + 分组] for i in range(0, len(结果), 分组))

        return 结果
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import patch

    with patch("__main__._win_取_machine_guid", return_value="示例机器"), patch("__main__._取_mac_十六进制", return_value="020000000001"):
        print("示例1：默认长度")
        print(获取机器码())

        print("示例2：截取八码")
        print(获取机器码(8))

        print("示例3：分组显示")
        print(获取机器码(12, 4))

        print("示例4：长度为零")
        print(获取机器码(0))

        print("示例5：不合法的分组")
        print(获取机器码(8, -1))

        print("示例6：应用场景：为设备台账生成可读编号")
        编号 = 获取机器码(16, 4)
        print({"资产编号": 编号, "用途": "报表终端"})
