from __future__ import annotations

import hashlib
import uuid
from typing import List, Optional

try:
    import winreg
except Exception:
    winreg = None


def 获取机器码(长度: int = 16, 分组: int = 0) -> Optional[str]:
    """获取当前计算机的短机器码。

    功能说明:
        - 这个函数用于根据当前电脑的一些稳定特征，生成一段较短的机器码字符串。
        - 它优先读取 Windows 的 ``MachineGuid``，再结合 MAC 地址做哈希，尽量兼顾“稳定”和“区分度”。
        - 它适合做设备登记、授权标识、安装实例识别这类场景；如果获取失败则返回 ``None``。

    参数
        长度: 生成结果的总长度，必须是大于 0 的整数。
        分组: 是否按固定长度加连字符分组显示，``0`` 表示不分组。

    返回值
        成功时返回机器码字符串；失败时返回 ``None``。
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


def _win_取_machine_guid() -> Optional[str]:
    try:
        if winreg is None:
            return None

        键对象 = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Cryptography",
            0,
            winreg.KEY_READ,
        )
        值, _ = winreg.QueryValueEx(键对象, "MachineGuid")
        if isinstance(值, str):
            值 = 值.strip()
            return 值 if 值 else None
        return None
    except Exception:
        return None


def _取_mac_十六进制() -> Optional[str]:
    try:
        node = uuid.getnode()
        if not isinstance(node, int) or node <= 0:
            return None
        return f"{node:012X}"
    except Exception:
        return None


if __name__ == "__main__":
    print("===== 示例1：基础用法-使用默认参数获取机器码 =====")
    print("结果:", 获取机器码())

    print("\n===== 示例2：基础用法-自定义长度 =====")
    print("结果:", 获取机器码(24))

    print("\n===== 示例3：边界情况-按4位分组显示 =====")
    print("结果:", 获取机器码(16, 4))

    print("\n===== 示例4：边界情况-非法长度会返回None =====")
    print("结果:", 获取机器码(0))

    print("\n===== 示例5：异常情况-非法分组参数会返回None =====")
    print("结果:", 获取机器码(16, -1))

    print("\n===== 示例6：应用场景-生成一条设备授权登记信息 =====")
    授权信息 = {
        "客户名称": "演示客户A",
        "机器码": 获取机器码(16, 4),
    }
    print("结果:", 授权信息)
