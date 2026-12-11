import subprocess
import os
import sys
import tempfile


def 封装代码_独立编译V1(脚本路径, 隐藏导入模块=None):
    """使用 PyInstaller 打包为单文件 EXE。

    功能说明:
        把脚本及所需依赖打入一个可执行文件，动态加载的模块可通过隐藏导入列表补充。

    Args:
        脚本路径 (str): 要打包的 Python 脚本完整路径。
        隐藏导入模块 (list[str] | None): 需要补充声明的隐藏导入模块列表。

    Returns:
        None: 执行打包并显示处理结果，调用结束时返回 None。
    """
    桌面路径 = os.path.join(os.path.expanduser("~"), "Desktop")
    pyinstaller_path = os.path.join(os.path.dirname(sys.executable), "Scripts", "pyinstaller.exe")

    if not os.path.isfile(pyinstaller_path):
        print(f"❌ 错误：未找到 pyinstaller.exe，请确认已正确安装。\n路径: {pyinstaller_path}")
        return

    if 隐藏导入模块 is not None:
        if isinstance(隐藏导入模块, str):
            print("❌ [类型错误] 隐藏导入模块不能是字符串，请使用 ['模块名'] 格式的列表")
            return
        if not isinstance(隐藏导入模块, (list, tuple)) or not all(isinstance(m, str) for m in 隐藏导入模块):
            print("❌ [类型错误] 隐藏导入模块参数必须是字符串列表，例如：['模块1', '模块2']")
            return

    try:
        with tempfile.TemporaryDirectory() as 临时目录:
            命令 = [
                pyinstaller_path,
                "--onefile",
                "--distpath", 桌面路径,
                "--workpath", 临时目录,
                "--specpath", 临时目录,
            ]

            if 隐藏导入模块:
                for 模块名 in 隐藏导入模块:
                    命令.append(f"--hidden-import={模块名}")

            命令.append(脚本路径)

            print(f"🚀 正在打包：{os.path.basename(脚本路径)}")
            subprocess.run(命令, check=True)
            print(f"✅ 打包成功：{os.path.basename(脚本路径)} 已输出至桌面。")

    except subprocess.CalledProcessError as e:
        print(f"❌ 打包失败（PyInstaller 出错）\n错误信息：{e}")
    except Exception as e:
        print(f"❌ 发生未知错误：{e}")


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
            封装代码_独立编译V1(str(脚本))
            print(打包.called)

            print("示例2：检查传入的入口文件")
            封装代码_独立编译V1(str(脚本))
            print(打包.call_args.args[0][-1])

            print("示例3：指定隐藏导入模块")
            封装代码_独立编译V1(str(脚本), ["csv"])
            print(打包.call_args.args[0])

            print("示例4：工具返回错误")
            打包.side_effect = subprocess.CalledProcessError(1, "模拟打包")
            封装代码_独立编译V1(str(脚本))

            print("示例5：缺少打包工具")
            工具.unlink()
            封装代码_独立编译V1(str(脚本))
            工具.touch()

            print("示例6：应用场景：批量准备两个日报工具的构建任务")
            打包.side_effect = None
            for 名称 in ("收款", "对账"):
                入口 = 根目录 / (名称 + ".py")
                入口.write_text("print(1)", encoding="utf-8")
                封装代码_独立编译V1(str(入口))
                print(打包.call_args.args[0][-1])
