import os


def 强制注销():
    """立即执行当前用户的强制注销命令。

    功能说明:
        - 这个函数用于直接调用系统注销命令，强制退出当前登录用户。
        - 它适合需要自动退出账号、切换值班用户或结束会话的场景。
        - 该函数执行后会真正中断当前会话，所以调用前要确认数据已经保存。

    Returns:
        None: 发出注销命令后返回 None；系统可能在函数返回前结束会话。
    """
    try:
        os.system("shutdown /l /f")
    except Exception:
        pass


if __name__ == "__main__":
    from unittest.mock import patch

    # 用模拟命令记录调用，系统不会实际执行。
    with patch.object(os, "system", return_value=0) as 系统命令:
        print("示例1：查看一次操作")
        结果 = 强制注销()
        print(系统命令.call_count, 结果)

        print("示例2：检查指令内容")
        强制注销()
        print(系统命令.call_args.args[0])

        print("示例3：命令返回非零状态")
        系统命令.return_value = 1
        print(强制注销())

        print("示例4：系统拒绝执行")
        系统命令.side_effect = PermissionError("模拟拒绝")
        print(强制注销())

        print("示例5：恢复可用后重新请求")
        系统命令.side_effect = None
        系统命令.return_value = 0
        强制注销()
        print(系统命令.called)

        print("示例6：应用场景：在维护流程中核对操作记录")
        系统命令.reset_mock()
        已确认维护窗口 = True
        if 已确认维护窗口:
            强制注销()
        print("已发出指令", 系统命令.call_count, "次")
