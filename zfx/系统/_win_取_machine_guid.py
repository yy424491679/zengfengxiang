from __future__ import annotations
from typing import List, Optional
try:
    import winreg
except Exception:
    winreg = None


def _win_取_machine_guid() -> Optional[str]:
    """获取 Windows 的 MachineGuid。

    功能说明:
        读取 Windows 注册表中的机器标识，读取失败或系统不支持时返回 None。

    Returns:
        str | None: 读取到的标识文本；系统不支持或值为空时返回 None。
    """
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


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch("__main__.winreg", new=Mock()) as 注册表:
        print("示例1：样本标识")
        注册表.QueryValueEx.return_value = ("sample-guid", 1)
        print(_win_取_machine_guid())

        print("示例2：去掉多余空格")
        注册表.QueryValueEx.return_value = ("  demo  ", 1)
        print(_win_取_machine_guid())

        print("示例3：空内容")
        注册表.QueryValueEx.return_value = ("", 1)
        print(_win_取_machine_guid())

        print("示例4：内容类型错误")
        注册表.QueryValueEx.return_value = (25, 1)
        print(_win_取_machine_guid())

        print("示例5：无权读取")
        注册表.OpenKey.side_effect = PermissionError()
        print(_win_取_machine_guid())

        print("示例6：应用场景：为设备报告准备可选标识")
        注册表.OpenKey.side_effect = None
        注册表.QueryValueEx.return_value = ("sample-02", 1)
        print({"标识": _win_取_machine_guid() or "未登记"})
