import json


def 格式化json(数据):
    r"""将 JSON 数据格式化后打印到控制台。

    功能说明:
        - 如果传入的是 Python 对象（dict / list），直接格式化打印；
        - 如果传入的是 JSON 字符串（哪怕一行），先解析再打印。

    Args:
        数据 (str | dict | list): 要解析或格式化输出的内容。
            dict / list：已解析好的 Python 对象；
            str：合法的 JSON 文本。若非合法 JSON，将提示并返回 False。

    Returns:
        bool: 打印成功 True；出错 False。

    Notes:
        内部逻辑：
            1) isinstance 判断是否为 str；
            2) 若为 str，尝试 json.loads 解析；
            3) 使用 json.dumps(indent=4, ensure_ascii=False) 生成格式化文本；
            4) print 输出；
            5) 捕获 TypeError（含不可序列化类型）及其它异常并返回 False。

        - 只负责打印，不修改输入；
        - 想得到格式化字符串请直接用 json.dumps(数据, indent=4, ensure_ascii=False)；
        - 含 datetime/Decimal/自定义对象时请先转换为基础类型。
    """
    try:
        if isinstance(数据, str):
            try:
                数据 = json.loads(数据)
            except json.JSONDecodeError as e:
                print(f"⚠️ 输入是字符串，但不是有效的 JSON：{e}")
                return False

        格式化文本 = json.dumps(数据, indent=4, ensure_ascii=False)
        print(格式化文本)
        return True

    except TypeError as e:
        print(f"❌ 数据包含无法被序列化的内容: {e}")
        return False
    except Exception as e:
        print(f"❌ 打印时出现异常: {e}")
        return False


if __name__ == "__main__":
    # 示例1：格式化字典
    格式化json({"姓名": "小陈"})

    # 示例2：解析 JSON 字符串
    格式化json('{"状态":"完成","数量":2}')

    # 示例3：空列表
    格式化json([])

    # 示例4：嵌套对象
    格式化json({"货架": [{"名称": "铅笔", "数量": 3}]})

    # 示例5：损坏的 JSON 文本
    print(格式化json("{"))

    # 示例6：应用场景：打印经过筛选的库存报告
    货物 = [{"名称": "铅笔", "库存": 1}, {"名称": "纸张", "库存": 9}]
    待补货 = [货品 for 货品 in 货物 if 货品["库存"] < 3]
    格式化json({"待补货": 待补货, "种数": len(待补货)})
