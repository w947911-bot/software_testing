from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_ui():
    driver = webdriver.Chrome()
    driver.get("https://电商平台域名/login")
    # 输入账号密码
    driver.find_element(By.ID, "username").send_keys("test_user")
    driver.find_element(By.ID, "password").send_keys("test_pwd")
    # 点击登录
    driver.find_element(By.ID, "login_btn").click()
    # 验证登录成功（假设成功后出现“欢迎”字样）
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'欢迎')]")))
    driver.quit()