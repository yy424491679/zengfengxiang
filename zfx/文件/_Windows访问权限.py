"""在 Windows 上为同目录暂存文件保留访问控制。"""

import os


def 复制Windows访问权限(来源, 目标):
    """把已有文件的访问控制规则复制到暂存文件。

    功能说明:
        把现有 Windows 文件的 DACL 和继承保护状态应用到暂存文件，再写入数据。
        调用方需要能读取来源的权限设置并修改目标的权限。发生错误会抛出 OSError。
        其他系统由原子写入函数按各自的文件模式处理，此处直接返回。

    Args:
        来源 (str | os.PathLike[str]): 已有权限模板的源文件路径。
        目标 (str | os.PathLike[str]): 接收结果的目标路径。

    Returns:
        None: Windows 上完成权限设置后返回；其他系统直接返回。

    Raises:
        OSError: 系统拒绝读取或设置访问权限。
    """
    if os.name != "nt":
        return

    from ctypes import WinDLL, WinError, byref, c_void_p
    from ctypes.wintypes import BOOL, DWORD, LPCWSTR, WORD
    from ctypes import POINTER

    安全库 = WinDLL("advapi32", use_last_error=True)
    内核库 = WinDLL("kernel32", use_last_error=True)
    读取权限 = 安全库.GetNamedSecurityInfoW
    读取权限.argtypes = (
        LPCWSTR, DWORD, DWORD, POINTER(c_void_p), POINTER(c_void_p),
        POINTER(c_void_p), POINTER(c_void_p), POINTER(c_void_p),
    )
    读取权限.restype = DWORD
    读取控制 = 安全库.GetSecurityDescriptorControl
    读取控制.argtypes = (c_void_p, POINTER(WORD), POINTER(DWORD))
    读取控制.restype = BOOL
    应用权限 = 安全库.SetNamedSecurityInfoW
    应用权限.argtypes = (LPCWSTR, DWORD, DWORD, c_void_p, c_void_p, c_void_p, c_void_p)
    应用权限.restype = DWORD
    释放 = 内核库.LocalFree
    释放.argtypes = (c_void_p,)
    释放.restype = c_void_p

    文件对象 = 1                    # SE_FILE_OBJECT
    访问列表项 = 0x00000004         # DACL_SECURITY_INFORMATION
    禁止继承 = 0x80000000           # PROTECTED_DACL_SECURITY_INFORMATION
    允许继承 = 0x20000000           # UNPROTECTED_DACL_SECURITY_INFORMATION
    访问列表已保护 = 0x1000         # SE_DACL_PROTECTED
    描述符 = c_void_p()
    访问列表 = c_void_p()
    状态 = 读取权限(os.fspath(来源), 文件对象, 访问列表项, None, None,
                  byref(访问列表), None, byref(描述符))
    if 状态:
        raise WinError(状态)
    try:
        控制位, 版本 = WORD(), DWORD()
        if not 读取控制(描述符, byref(控制位), byref(版本)):
            from ctypes import get_last_error
            raise WinError(get_last_error())
        继承设置 = 禁止继承 if 控制位.value & 访问列表已保护 else 允许继承
        状态 = 应用权限(os.fspath(目标), 文件对象, 访问列表项 | 继承设置,
                      None, None, 访问列表, None)
        if 状态:
            raise WinError(状态)
    finally:
        释放(描述符)


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根 = Path(临时目录)
        来源文件 = 根 / "清单.txt"
        来源文件.write_text("订单", encoding="utf-8")
        目标文件 = 根 / "暂存.txt"
        目标文件.touch()

        # 示例1：在写入暂存文件前复制现有权限
        复制Windows访问权限(来源文件, 目标文件)

        # 示例2：路径也可以是字符串
        复制Windows访问权限(str(来源文件), str(目标文件))

        # 示例3：再应用同一份权限，不改动文件内容
        复制Windows访问权限(来源文件, 目标文件)
        print(目标文件.stat().st_size)

        # 示例4：多份暂存文件可分别使用同一份访问设置
        第二份 = 根 / "另一个暂存.txt"
        第二份.touch()
        复制Windows访问权限(来源文件, 第二份)

        # 示例5：在 Windows 上读取不存在的来源会抛出异常
        try:
            复制Windows访问权限(根 / "不存在.txt", 目标文件)
        except OSError as 错误:
            print(错误)

        # 示例6：按照原清单的访问权限写一份汇总文件
        复制Windows访问权限(来源文件, 目标文件)
        目标文件.write_text("共 1 条", encoding="utf-8")
        print(目标文件.read_text(encoding="utf-8"))
