# file: test_browser.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

def test_login_page():
    
    # 告诉 Selenium 驱动程序的确切位置
    service = Service(executable_path="chromedriver.exe")
    
    # 使用这个 service 来启动 Chrome
    driver = webdriver.Chrome(service=service)
    
    driver.get("http://127.0.0.1:5000/login")
    assert "登录" in driver.page_source
    driver.quit()