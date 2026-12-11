import platform
import subprocess
from ipaddress import ip_address


def 设置系统DNS(适配器名: str, 主DNS: str, 备DNS: str = None) -> bool:
    """修改指定网络适配器的 DNS 配置。

    功能说明:
        - 这个函数用于把系统某个网络适配器的 DNS 服务器改成你指定的地址。
        - 它适合在网络排障、批量配置新电脑、自动化切换公共 DNS 时使用。
        - 这个函数会真正修改系统网络设置，通常需要管理员权限；执行失败时返回 ``False``。

    Args:
        适配器名 (str): 网络适配器或网络服务名称。
        主DNS (str): 主 DNS 服务器地址。
        备DNS (str): 备 DNS 服务器地址，可以不填。

    Returns:
        bool: 修改成功时返回 ``True``；失败时返回 ``False``。
    """
    try:
        系统名称 = platform.system().lower()
        ip_address(主DNS)
        if 备DNS:
            ip_address(备DNS)

        if 系统名称 == "windows":
            主命令 = subprocess.run(
                ["netsh", "interface", "ip", "set", "dns", f"name={适配器名}", "static", 主DNS],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            if 主命令.returncode != 0:
                return False

            if 备DNS:
                备用结果 = subprocess.run(
                    ["netsh", "interface", "ip", "add", "dns", f"name={适配器名}", 备DNS, "index=2"],
                    check=False,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                if 备用结果.returncode != 0:
                    return False

            刷新结果 = subprocess.run(
                ["ipconfig", "/flushdns"],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return 刷新结果.returncode == 0

        if 系统名称 == "linux":
            内容 = f"nameserver {主DNS}\n"
            if 备DNS:
                内容 += f"nameserver {备DNS}\n"
            with open("/etc/resolv.conf", "w", encoding="utf-8") as 文件:
                文件.write(内容)
            重启结果 = subprocess.run(
                ["systemctl", "restart", "systemd-resolved"],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return 重启结果.returncode == 0

        if 系统名称 == "darwin":
            命令 = ["networksetup", "-setdnsservers", 适配器名, 主DNS]
            if 备DNS:
                命令.append(备DNS)
            结果 = subprocess.run(
                命令,
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return 结果.returncode == 0

        return False
    except Exception:
        return False


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    # 固定为 Windows 分支，并替换系统命令，示例不会写入网络设置。
    with patch.object(platform, "system", return_value="Windows"), patch.object(subprocess, "run", return_value=Mock(returncode=0)) as 执行:
        print("示例1：指定主服务器")
        print(设置系统DNS("示例网卡", "192.0.2.53"))

        print("示例2：同时指定备用")
        print(设置系统DNS("示例网卡", "192.0.2.53", "192.0.2.54"))

        print("示例3：非法主地址")
        print(设置系统DNS("示例网卡", "bad"))

        print("示例4：非法备用地址")
        print(设置系统DNS("示例网卡", "192.0.2.53", "bad"))

        print("示例5：命令返回失败")
        执行.return_value.returncode = 1
        print(设置系统DNS("示例网卡", "192.0.2.53"))

        print("示例6：应用场景：为两个测试网卡登记配置结果")
        执行.return_value.returncode = 0
        for 名称 in ("办公", "测试"):
            print(名称, 设置系统DNS(名称, "192.0.2.53"))
