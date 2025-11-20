import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
import time


# 初始化浏览器（使用本地Chrome驱动）
@pytest.fixture(scope="module")
def driver():
    chrome_service = Service("./chromedriver-win64/chromedriver.exe")   # 替换为实际驱动路径
    driver = webdriver.Chrome(service=chrome_service)
    driver.maximize_window()
    driver.implicitly_wait(3)  # 全局隐式等待
    yield driver
    driver.quit()


# 辅助函数：等待元素并返回
def wait_element(driver, by, value, timeout=5):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


# 辅助函数：清除并输入内容
def input_text(element, text):
    element.clear()
    element.send_keys(text)


# 用例1：正确账号密码登录
def test_login_success(driver):
    driver.get("http://127.0.0.1:5000")  # 访问登录页

    # 输入账号密码
    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")

    input_text(username, "admin")
    input_text(password, "123456")
    submit.click()

    # 验证首页内容
    WebDriverWait(driver, 5).until(EC.url_contains("/home"))
    assert "欢迎登录系统！" in driver.page_source
    assert "登录用户：admin" in driver.page_source

    # 返回登录页（退出登录）
    driver.get("http://127.0.0.1:5000/logout")
    driver.get("http://127.0.0.1:5000")


# 用例2：用户名错误
def test_login_username_error(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "test_user")
    input_text(password, "123456")
    submit.click()

    WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
    assert error_msg.text == "用户名或密码错误"


# 用例3：密码错误
def test_login_password_error(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "admin")
    input_text(password, "wrong_pass")
    submit.click()

    WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
    assert error_msg.text == "用户名或密码错误"


# 用例4：用户名空
def test_login_username_empty(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "")  # 用户名留空
    input_text(password, "123456")
    submit.click()

    WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
    assert error_msg.text == "用户名不能为空"


# 用例5：密码空
def test_login_password_empty(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "admin")
    input_text(password, "")  # 密码留空
    submit.click()

    WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
    assert error_msg.text == "密码不能为空"


# 用例6：SQL注入尝试
def test_login_sql_injection(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "' OR 1=1 --")
    input_text(password, "any_pass")
    submit.click()

    WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
    assert error_msg.text == "用户名或密码错误"
    assert "home" not in driver.current_url


# 用例7：密码长度小于6位（触发缺陷，预期失败）
def test_login_password_length(driver):
    driver.get("http://127.0.0.1:5000")

    username = wait_element(driver, By.ID, "username")
    password = wait_element(driver, By.ID, "password")
    submit = wait_element(driver, By.TAG_NAME, "button")
    error_msg = wait_element(driver, By.ID, "error-msg")

    input_text(username, "admin")
    input_text(password, "123")  # 密码长度仅3位（缺陷触发点）
    submit.click()

    # 预期：显示“密码长度不能小于6位”，实际：登录成功（缺陷）
    try:
        WebDriverWait(driver, 3).until(EC.visibility_of(error_msg))
        assert error_msg.text == "密码长度不能小于6位"
    except:
        # 捕获跳转异常，确认缺陷存在
        assert "欢迎登录系统！" in driver.page_source
        # 退出登录，恢复环境
        driver.get("http://127.0.0.1:5000/logout")
        driver.get("http://127.0.0.1:5000")
        raise AssertionError("密码长度小于6位仍可登录，存在功能缺陷！")


if __name__ == "__main__":
    pytest.main(["-v", "test_login.py", "--html=login_test_report.html"])