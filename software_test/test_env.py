from selenium import webdriver
from selenium.webdriver.chrome.service import Service  # 新增：导入Service类
# 手动指定驱动路径
chrome_service = Service("./chromedriver-win64/chromedriver.exe")  # 指定驱动路径
driver = webdriver.Chrome(service=chrome_service)  # 用service参数传入
driver.get("https://www.baidu.com")
print("环境配置成功，浏览器已启动！")
driver.quit()