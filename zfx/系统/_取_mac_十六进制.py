from __future__ import annotations
import uuid
from typing import List, Optional


def _取_mac_十六进制() -> Optional[str]:
    """将系统节点地址转成适合计算机器标识的文本。

    功能说明:
        把系统节点标识格式化为十二位十六进制字符串，供机器码计算使用。

    Returns:
        str | None: 十二位大写十六进制地址，获取失败时返回 None。
    """
    try:
        node = uuid.getnode()
        if not isinstance(node, int) or node <= 0:
            return None
        return f"{node:012X}"
    except Exception:
        return None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    with patch.object(uuid, "getnode") as 查询:
        print("示例1：常规节点编号")
        查询.return_value = 0x020000000001
        print(_取_mac_十六进制())

        print("示例2：需要前导零")
        查询.return_value = 1
        print(_取_mac_十六进制())

        print("示例3：零值")
        查询.return_value = 0
        print(_取_mac_十六进制())

        print("示例4：类型无效")
        查询.return_value = None
        print(_取_mac_十六进制())

        print("示例5：查询失败")
        查询.side_effect = OSError()
        print(_取_mac_十六进制())

        print("示例6：应用场景：生成设备清单显示项")
        查询.side_effect = None
        查询.return_value = 0x020000000003
        print({"节点标识": _取_mac_十六进制()})
