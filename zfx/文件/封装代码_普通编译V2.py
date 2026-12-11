import subprocess
import os
import sys
import tempfile


def 封装代码_普通编译V2(脚本路径):
    """使用 PyInstaller 将 Python 脚本打包为普通目录结构 EXE。

    参数
        脚本路径: 要打包的 Python 脚本完整路径。
    """
    try:
        桌面路径 = os.path.join(os.path.expanduser("~"), "Desktop")

        pyinstaller_path = os.path.join(os.path.dirname(sys.executable), "Scripts", "pyinstaller.exe")

        if not os.path.exists(pyinstaller_path):
            raise FileNotFoundError(f"未找到 pyinstaller，请确保它已正确安装。当前路径：{pyinstaller_path}")

        with tempfile.TemporaryDirectory() as 临时目录:
            subprocess.run(
                [pyinstaller_path, "--distpath", 桌面路径, "--workpath", 临时目录, "--specpath", 临时目录, 脚本路径],
                check=True,
            )

        print(f"成功将 {脚本路径} 打包成 EXE 文件，并保存在桌面。")
    except subprocess.CalledProcessError as e:
        print(f"打包过程中出现错误: {e}")
    except FileNotFoundError as e:
        print(str(e))
