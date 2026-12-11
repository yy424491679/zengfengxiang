def 目录树(目录, 层级=0):
    """打印带有层级结构的目录树。

    功能说明:
        接收代表层级关系的字典或列表，再用缩进显示结构；不会扫描磁盘。

    Args:
        目录 (dict | list): 目录结构的数据，字典或列表形式。
        层级 (int): 当前层级的缩进。默认是 0。

    Returns:
        bool: 如果打印过程中没有出现异常，返回 True；否则返回 False。
    """
    try:
        if isinstance(目录, dict):
            for 键, 值 in 目录.items():
                print("    " * 层级 + str(键))
                if isinstance(值, (dict, list)):
                    目录树(值, 层级 + 1)
                else:
                    print("    " * (层级 + 1) + str(值))
        elif isinstance(目录, list):
            for 项 in 目录:
                if isinstance(项, (dict, list)):
                    目录树(项, 层级 + 1)
                else:
                    print("    " * 层级 + str(项))
        return True
    except Exception as e:
        print(f"打印时出现异常: {e}")
        return False


if __name__ == "__main__":
    # 示例1：查看字典层级
    目录树({"项目": {"文档": "说明.txt"}})

    # 示例2：查看列表
    目录树(["一.txt", "二.txt"])

    # 示例3：空树
    print(目录树({}))

    # 示例4：指定起始缩进
    目录树({"文档": "说明.txt"}, 层级=1)

    # 示例5：缩进类型写错
    print(目录树({"文档": "说明.txt"}, 层级="一级"))

    # 示例6：应用场景：按文件类型生成归档预览
    文件清单 = ["报告.txt", "报价.csv", "通知.txt"]
    归档 = {}
    for 文件名 in 文件清单:
        后缀 = 文件名.rsplit(".", 1)[-1]
        归档.setdefault(后缀, []).append(文件名)
    目录树(归档)
