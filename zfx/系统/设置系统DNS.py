import platform
import subprocess
from ipaddress import ip_address


def 设置系统DNS(适配器名: str, 主DNS: str, 备DNS: str = None) -> bool:
    """修改指定网络适配器的 DNS 配置。

    功能说明:
        - 这个函数用于把系统某个网络适配器的 DNS 服务器改成你指定的地址。
        - 它适合在网络排障、批量配置新电脑、自动化切换公共 DNS 时使用。
        - 这个函数会真正修改系统网络设置，通常需要管理员权限；执行失败时返回 ``False``。

    参数
        适配器名: 网络适配器或网络服务名称。
        主DNS: 主 DNS 服务器地址。
        备DNS: 备 DNS 服务器地址，可以不填。

    返回值
        修改成功时返回 ``True``；失败时返回 ``False``。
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
    print("===== 示例1：基础用法-设置主DNS =====")
    print("结果:", '例如：设置系统DNS("以太网", "8.8.8.8")')

    print("\n===== 示例2：基础用法-同时设置主DNS和备DNS =====")
    print("结果:", '例如：设置系统DNS("Wi-Fi", "223.5.5.5", "223.6.6.6")')

    print("\n===== 示例3：边界情况-示例默认不自动执行系统修改 =====")
    是否执行 = False
    if 是否执行:
        print("结果:", 设置系统DNS("以太网", "8.8.8.8", "1.1.1.1"))
    else:
        print("结果:", "未执行 DNS 修改。")

    print("\n===== 示例4：边界情况-通常需要管理员权限 =====")
    print("结果:", "如果权限不足，函数会返回 False。")

    print("\n===== 示例5：异常情况-适配器名称写错也会失败 =====")
    print("结果:", "例如适配器名不存在时，修改不会成功。")

    print("\n===== 示例6：应用场景-批量部署新电脑时按配置切换公共DNS =====")
    配置 = {
        "适配器名": "以太网",
        "主DNS": "119.29.29.29",
        "备DNS": "223.5.5.5",
        "是否执行": False,
    }
    if 配置["是否执行"]:
        结果 = 设置系统DNS(配置["适配器名"], 配置["主DNS"], 配置["备DNS"])
        print("结果:", 结果)
    else:
        print("结果:", 配置)
