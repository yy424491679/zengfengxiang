import pyotp
import time


def totp_生成验证码(密钥):
    """生成当前时间的 TOTP 验证码，并估算剩余有效时间。

    功能说明:
        生成当前时间的 TOTP 验证码，并估算剩余有效时间。

    Args:
        密钥 (str): 用于生成 TOTP 验证码的密钥，通常是基于共享密钥的字符串。

    Returns:
        tuple[str, int] | tuple[None, None]: 成功返回当前验证码和有效期剩余秒数；生成失败返回 (None, None)。

    Notes:
        - 密钥将自动去除空格并转为大写，确保符合规范。
        - 剩余有效时间表示当前验证码的有效时间，单位为秒。

    Examples:
        验证码, 剩余时间 = zfx_totp.totp_生成验证码('JBSWY3DPEHPK3PXP')
        if 验证码:
            print(f"生成的验证码是 {验证码}, 剩余有效时间为 {剩余时间} 秒")
        else:
            print("生成验证码失败")
    """
    try:
        # 移除空格并将密钥转为大写
        密钥 = 密钥.replace(' ', '').upper()

        # 创建一个 TOTP 对象
        totp = pyotp.TOTP(密钥)

        # 生成当前的 TOTP 验证码
        验证码 = totp.now()

        # 计算剩余有效时间
        剩余有效时间 = totp.interval - (int(time.time()) % totp.interval)

        return 验证码, 剩余有效时间
    except Exception:
        return None, None


if __name__ == "__main__":
    # 此密钥由公开的演示字符串生成，不对应任何账号。
    import base64

    示例密钥 = base64.b32encode(b"documentation sample").decode("ascii")

    # 示例1：查看演示验证码和剩余秒数
    验证码, 秒数 = totp_生成验证码(示例密钥)
    print(验证码, 秒数)

    # 示例2：接受小写密钥
    print(totp_生成验证码(示例密钥.lower()))

    # 示例3：忽略密钥中间的空格
    分组密钥 = " ".join(示例密钥[i:i + 4] for i in range(0, len(示例密钥), 4))
    print(totp_生成验证码(分组密钥))

    # 示例4：非法 Base32 字符
    print(totp_生成验证码("*bad*"))

    # 示例5：输入类型错误
    print(totp_生成验证码(None))

    # 示例6：根据剩余时间决定是否提供本轮演示码
    验证码, 剩余秒数 = totp_生成验证码(示例密钥)
    if 验证码 and 剩余秒数 >= 5:
        print("演示码", 验证码, "有效秒数", 剩余秒数)
    else:
        print("等待下一个时间窗口")
