import os


def 强制重启():
    """立即执行系统强制重启命令。

    功能说明:
        - 这个函数用于直接调用系统重启命令，让当前电脑立刻重启。
        - 它适合安装完成后需要自动重启、无人值守设备重启维护等场景。
        - 该函数执行后会真正影响当前系统，所以调用前要确认没有未保存的数据。

    Returns:
        None: 发出重启命令后返回 None；系统可能在函数返回前结束会话。
    """
    try:
        os.system("shutdown /r /f /t 0")
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import patch

    # 用模拟命令记录调用，系统不会实际执行。
    with patch.object(os, "system", return_value=0) as 系统命令:
        print("示例1：查看一次操作")
        结果 = 强制重启()
        print(系统命令.call_count, 结果)

        print("示例2：检查指令内容")
        强制重启()
        print(系统命令.call_args.args[0])

        print("示例3：命令返回非零状态")
        系统命令.return_value = 1
        print(强制重启())

        print("示例4：系统拒绝执行")
        系统命令.side_effect = PermissionError("模拟拒绝")
        print(强制重启())

        print("示例5：恢复可用后重新请求")
        系统命令.side_effect = None
        系统命令.return_value = 0
        强制重启()
        print(系统命令.called)

        print("示例6：应用场景：在维护流程中核对操作记录")
        系统命令.reset_mock()
        已确认维护窗口 = True
        if 已确认维护窗口:
            强制重启()
        print("已发出指令", 系统命令.call_count, "次")
