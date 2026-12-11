import subprocess
import os
import sys
import tempfile


def 封装代码_独立编译V2(脚本路径):
    """使用 PyInstaller 将 Python 脚本打包为单文件 EXE。

    功能说明:
        在临时工作目录中调用当前环境的 PyInstaller，将单文件产物输出到桌面。

    Args:
        脚本路径 (str): 要打包的 Python 脚本完整路径。

    Returns:
        None: 执行打包并显示处理结果，调用结束时返回 None。
    """
    try:
        桌面路径 = os.path.join(os.path.expanduser("~"), "Desktop")

        pyinstaller_path = os.path.join(os.path.dirname(sys.executable), "Scripts", "pyinstaller.exe")

        if not os.path.isfile(pyinstaller_path):
            raise FileNotFoundError(f"无法找到 pyinstaller.exe，请确保已安装 PyInstaller。")

        with tempfile.TemporaryDirectory() as 临时目录:
            subprocess.run(
                [pyinstaller_path, "--onefile", "--distpath", 桌面路径, "--workpath", 临时目录, "--specpath", 临时目录, 脚本路径],
                check=True,
            )

        print(f"成功将 {脚本路径} 打包成 EXE 文件，并保存在桌面。")
    except subprocess.CalledProcessError as e:
        print(f"打包过程中出现错误: {e}")
    except FileNotFoundError as e:
        print(e)


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as 临时目录:
        根目录 = Path(临时目录)
        import os
        import subprocess
        from unittest.mock import patch

        脚本 = 根目录 / "入门.py"
        脚本.write_text("print(42)", encoding="utf-8")
        # 给旧版打包入口准备模拟解释器、模拟工具和模拟桌面。
        工具目录 = 根目录 / "Scripts"
        工具目录.mkdir()
        工具 = 工具目录 / "pyinstaller.exe"
        工具.touch()
        with patch.object(sys, "executable", str(根目录 / "python.exe")), patch.object(os.path, "expanduser", return_value=str(根目录)), patch.object(subprocess, "run") as 打包:
            print("示例1：查看打包任务")
            封装代码_独立编译V2(str(脚本))
            print(打包.called)

            print("示例2：检查传入的入口文件")
            封装代码_独立编译V2(str(脚本))
            print(打包.call_args.args[0][-1])

            print("示例3：包含空格的脚本路径")
            另一脚本 = 根目录 / "新版 入口.py"
            另一脚本.touch()
            封装代码_独立编译V2(str(另一脚本))
            print(打包.call_args.args[0][-1])

            print("示例4：工具返回错误")
            打包.side_effect = subprocess.CalledProcessError(1, "模拟打包")
            封装代码_独立编译V2(str(脚本))

            print("示例5：缺少打包工具")
            工具.unlink()
            封装代码_独立编译V2(str(脚本))
            工具.touch()

            print("示例6：应用场景：批量准备两个日报工具的构建任务")
            打包.side_effect = None
            for 名称 in ("收款", "对账"):
                入口 = 根目录 / (名称 + ".py")
                入口.write_text("print(1)", encoding="utf-8")
                封装代码_独立编译V2(str(入口))
                print(打包.call_args.args[0][-1])
