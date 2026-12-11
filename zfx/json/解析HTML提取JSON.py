from html.parser import HTMLParser
import json
from typing import List, Tuple, Union, Any, Optional


def 解析HTML提取JSON(
        文本: str,
        *,
        只搜_script: bool = True,
        返回原始片段: bool = False,
) -> List[Union[Any, Tuple[Any, str]]]:
    """从网页源码中依出现顺序解析 JSON 对象和数组。

    功能说明:
        从网页源码中依出现顺序解析 JSON 对象和数组。

    Args:
        文本 (str): 网页源码或含 JSON 的文本。
        只搜_script (bool): 默认 True，优先读取 script 标签内容；没有非空脚本时扫描全文。
            传入 False 时始终扫描全文。
        返回原始片段 (bool): 默认 False。传入 True 后，每项为 (解析结果, 原始文本)。

    Returns:
        List[Union[Any, Tuple[Any, str]]]: 返回列表；无匹配项或输入无法处理时返回空列表。只尝试解析括号配对的
            外层对象和数组。单引号键、尾逗号等无法经 json.loads 解析的候选会被跳过。
            空的花括号也会匹配，因此 JavaScript 的空语句块和 JSON 空对象无法区分。

    Examples:
        >>> 解析HTML提取JSON('<script>let data = { "编号": 1 }; let rows = [];</script>')
        [{'编号': 1}, []]
    """

    try:
        # ---------- 内部工具：收集 <script> 文本 ----------
        class _ScriptCollector(HTMLParser):
            def __init__(self) -> None:
                super().__init__()
                self._in_script = False
                self._buf: Optional[List[str]] = None
                self.scripts: List[str] = []

            def handle_starttag(self, tag: str, attrs) -> None:
                if tag.lower() == "script":
                    self._in_script = True
                    self._buf = []

            def handle_data(self, data: str) -> None:
                if self._in_script and self._buf is not None:
                    self._buf.append(data)

            def handle_endtag(self, tag: str) -> None:
                if tag.lower() == "script":
                    self._in_script = False
                    if self._buf is not None:
                        self.scripts.append("".join(self._buf))
                    self._buf = None

        # ---------- 内部工具：栈式扫描提取候选 JSON 片段 ----------
        def _平衡扫描_提取候选JSON片段(文本块: str) -> List[Tuple[int, int, str]]:
            结果: List[Tuple[int, int, str]] = []
            n = len(文本块)

            栈: List[str] = []
            起点: Optional[int] = None
            处于字符串 = False
            字符串引号: Optional[str] = None  # '"' or "'"
            转义中 = False

            i = 0
            while i < n:
                ch = 文本块[i]

                if 处于字符串:
                    if 转义中:
                        转义中 = False
                    else:
                        if ch == "\\":
                            转义中 = True
                        elif ch == 字符串引号:
                            处于字符串 = False
                            字符串引号 = None
                    i += 1
                    continue

                # 不在字符串里
                if ch == '"' or ch == "'":
                    处于字符串 = True
                    字符串引号 = ch
                    i += 1
                    continue

                if ch == "{" or ch == "[":
                    if not 栈:
                        起点 = i
                    栈.append(ch)
                elif ch == "}" or ch == "]":
                    if 栈:
                        左 = 栈.pop()
                        if (左, ch) not in {("{", "}"), ("[", "]")}:
                            栈.clear()
                            起点 = None
                        elif not 栈 and 起点 is not None:
                            片段 = 文本块[起点:i + 1]
                            结果.append((起点, i + 1, 片段))
                            起点 = None
                    # 孤立右括号直接忽略
                i += 1

            return 结果

        # ---------- 主流程 ----------
        搜索集合: List[str] = []
        if 只搜_script:
            解析器 = _ScriptCollector()
            解析器.feed(文本 or "")
            搜索集合 = [s for s in 解析器.scripts if s] or [文本 or ""]
        else:
            搜索集合 = [文本 or ""]

        命中: List[Union[Any, Tuple[Any, str]]] = []

        for 源 in 搜索集合:
            for _, _, 片段 in _平衡扫描_提取候选JSON片段(源):
                try:
                    obj = json.loads(片段)
                except Exception:
                    continue
                命中.append((obj, 片段) if 返回原始片段 else obj)

        return 命中

    except Exception:
        # 任何异常都返回空列表，确保不抛错
        return []


if __name__ == "__main__":
    print("示例1 · 脚本对象")
    print(解析HTML提取JSON('<script>{"编号": 1}</script>'))

    print("示例2 · 脚本数组")
    print(解析HTML提取JSON('<script>[1, 2]</script>'))

    print("示例3 · 空对象")
    print(解析HTML提取JSON('<script>{}</script>'))

    print("示例4 · 从页面正文读取")
    print(解析HTML提取JSON('<p>{ "编号": 2 }</p>', 只搜_script=False))

    print("示例5 · 不符合 JSON 语法")
    print(解析HTML提取JSON("<script>{'错误': 1}</script>"))

    print("示例6 · 应用场景：从页面数据提取商品编号")
    网页 = '<script>const a = {"商品号": 12}; const b = {"商品号": 15};</script>'
    for 对象 in 解析HTML提取JSON(网页):
        if isinstance(对象, dict) and "商品号" in 对象:
            print("商品号", 对象["商品号"])
