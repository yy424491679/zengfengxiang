import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def 等待元素出现(驱动器对象, 定位方法, 定位值, 超时时间=30):
    """等待元素出现在 DOM 中。

    功能说明:
        等待元素出现在 DOM 中。

    Args:
        驱动器对象 (selenium.webdriver.remote.webdriver.WebDriver): 浏览器驱动对象。
        定位方法 (str): 用于定位元素的方式（不需要输入 By.），例如:
            - "ID": 通过元素的 ID 属性定位。
            - "XPATH": 通过元素的 XPATH 路径定位。
            - "NAME": 通过元素的 NAME 属性定位。
            - "CSS_SELECTOR": 通过 CSS 选择器定位。
            - "CLASS_NAME": 通过元素的 CLASS 属性定位。
        定位值 (str): 元素的具体定位值，例如元素的 ID、XPATH 等。
        超时时间 (int | float): 最大等待时间，默认 30 秒。

    Returns:
        WebElement | None: 返回查到的元素对象；超时或定位失败时返回 None。
    """
    try:
        # 使用 getattr 动态获取 By 类中的常量
        定位方法常量 = getattr(By, 定位方法.upper())

        # 使用 WebDriverWait 等待元素出现在 DOM 中
        元素对象 = WebDriverWait(驱动器对象, 超时时间).until(EC.presence_of_element_located((定位方法常量, 定位值)))

        # 出现后等待 1 秒，确保稳定性
        time.sleep(1)

        return 元素对象  # 返回元素对象
    except Exception:
        return None  # 超时或发生异常时返回 None


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    驱动 = Mock()
    元素 = Mock()
    元素.text = "保存书目"
    元素.is_displayed.return_value = True
    元素.is_enabled.return_value = True
    驱动.find_element.return_value = 元素

    # 示例1：等待保存按钮
    with patch("time.sleep"):
        print(等待元素出现(驱动, "ID", "save", 超时时间=0.01) is 元素)

    # 示例2：使用 CSS 或多个候选
    with patch("time.sleep"):
        print(等待元素出现(驱动, "CSS_SELECTOR", ".save", 超时时间=0.01) is 元素)

    # 示例3：空候选或不支持的定位方式
    print(等待元素出现(驱动, "不存在", "save", 超时时间=0.01))

    # 示例4：没有浏览器会话
    print(等待元素出现(None, "ID", "save", 超时时间=0.01))

    # 示例5：驱动报告页面已关闭
    驱动.find_element.side_effect = RuntimeError("模拟页面已关闭")
    print(等待元素出现(驱动, "ID", "save", 超时时间=0.01))

    # 示例6：完成定位后读取控件或提交表单
    驱动.find_element.side_effect = None
    with patch("time.sleep"):
        结果 = 等待元素出现(驱动, "ID", "save", 超时时间=0.01)
        if 结果 is not None:
            print("找到控件", 结果.text)
