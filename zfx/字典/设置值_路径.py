from __future__ import annotations

from typing import Any, List, Sequence, Union


_路径类型 = Union[str, Sequence[Any]]


def 设置值_路径(
    数据: Any,
    键路径: _路径类型,
    值: Any,
    分隔符: str = ".",
    键转字符串: bool = True,
) -> bool:
    """根据路径把值写入嵌套字典或列表中。

    功能说明:
        - 这个函数用于根据路径把值写入嵌套字典或列表中。
        - 当中间层还不存在时，它会自动帮你补出需要的字典或列表结构。
        - 它适合处理接口组装、配置写入、动态生成多层业务数据这类场景。

    Args:
        数据 (Any): 通常为 dict 或 list 的嵌套结构。
        键路径 (_路径类型): 路径字符串或路径序列。
            - 字符串示例： "a.b.0.c"
            - 列表示例： ["a", "b", 0, "c"]
        值 (Any): 需要写入目标路径的值。
        分隔符 (str): 字符串路径的分隔符，默认 "."。
        键转字符串 (bool): 当走 dict 写入时，是否将键统一转为 str。默认 True。

    Returns:
        bool: 成功时原地写入并返回 ``True``。路径无效时返回 ``False``，原容器中的内容保持原样。
    """

    def _写入(容器, 键, 值):
        if isinstance(容器, list) and 键 >= len(容器):
            新成员 = [None] * (键 - len(容器))
            新成员.append(值)
            容器.extend(新成员)
        else:
            容器[键] = 值

    try:
        if isinstance(键路径, str):
            if 键路径 == "":
                return False
            路径列表: List[Any] = 键路径.split(分隔符)
        elif isinstance(键路径, (list, tuple)):
            if len(键路径) == 0:
                return False
            路径列表 = list(键路径)
        else:
            return False

        if not isinstance(数据, (dict, list)):
            return False

        当前 = 数据
        待挂接 = None
        缺失 = object()
        for 位置, 段 in enumerate(路径列表):
            if isinstance(当前, dict):
                键 = str(段) if 键转字符串 else 段
                子项 = 当前.get(键, 缺失)
            else:
                键 = 段 if isinstance(段, int) else int(str(段))
                if 键 < 0:
                    return False
                子项 = 当前[键] if 键 < len(当前) else None
                if 子项 is None:
                    子项 = 缺失

            if 位置 == len(路径列表) - 1:
                _写入(当前, 键, 值)
                if 待挂接 is not None:
                    _写入(*待挂接)
                return True

            if 子项 is 缺失:
                下一段 = 路径列表[位置 + 1]
                try:
                    需要列表 = not isinstance(下一段, bool) and (
                        isinstance(下一段, int) or str(下一段).isdigit()
                    )
                except Exception:
                    需要列表 = False
                子项 = [] if 需要列表 else {}
                if 待挂接 is None:
                    # 先构建独立分支，后续路径全部有效时再挂回原容器。
                    待挂接 = (当前, 键, 子项)
                else:
                    _写入(当前, 键, 子项)
            elif not isinstance(子项, (dict, list)):
                return False
            当前 = 子项
        return False
    except Exception:
        return False


if __name__ == "__main__":
    print("===== 示例1：基础用法 =====")
    数据 = {}
    print("结果:", 设置值_路径(数据, "用户.信息.0.城市", "上海"))
    print("数据:", 数据)

    print("\n===== 示例2：使用列表路径 =====")
    数据 = {}
    print("结果:", 设置值_路径(数据, ["用户", "信息", 0, "年龄"], 18))
    print("数据:", 数据)

    print("\n===== 示例3：边界情况-空路径 =====")
    数据 = {}
    print("结果:", 设置值_路径(数据, "", "上海"))
    print("数据:", 数据)

    print("\n===== 示例4：异常情况-数据不是字典或列表 =====")
    数据 = "不是字典"
    print("结果:", 设置值_路径(数据, "用户.信息.0.城市", "上海"))
    print("数据:", 数据)

    print("\n===== 示例5：特殊值情况-覆盖已有值 =====")
    数据 = {"用户": {"信息": [{"城市": "北京"}]}}
    print("结果:", 设置值_路径(数据, "用户.信息.0.城市", None))
    print("数据:", 数据)

    print("\n===== 示例6：应用场景-写入订单收货人信息 =====")
    数据 = {}
    print("结果:", 设置值_路径(数据, "订单.收货信息.0.联系人", "张三"))
    print("数据:", 数据)
