from selenium import webdriver
from selenium.webdriver.chrome.service import Service  # 新增：导入Service类
from selenium.webdriver.common.by import By
import time


def test_login_page_chrome():
    """测试Chrome浏览器兼容性"""
    # 初始化Chrome驱动（Selenium 4.x写法）
    chrome_service = Service("./chromedriver-win64/chromedriver.exe")  # 指定驱动路径
    driver = webdriver.Chrome(service=chrome_service)  # 用service参数传入
    driver.maximize_window()  # 最大化窗口

    # 后续代码不变...
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(1)
    assert "系统登录" in driver.page_source, "Chrome中登录页内容异常！"
    # ...其余断言和操作


def test_login_page_firefox():
    """测试Firefox浏览器兼容性"""
    try:
        from selenium.webdriver.firefox.service import Service as FirefoxService  # 新增
        firefox_service = FirefoxService("./geckodriver.exe")
        driver = webdriver.Firefox(service=firefox_service)  # Firefox同理
        driver.maximize_window()
        driver.get("http://127.0.0.1:5000/login")
        time.sleep(1)
        assert "系统登录" in driver.page_source, "Firefox中登录页内容异常！"
        print("Firefox浏览器兼容性测试通过！")
        driver.quit()
    except Exception as e:
        print(f"Firefox测试失败：{e}")


# 执行测试
if __name__ == "__main__":
    test_login_page_chrome()
    test_login_page_firefox()