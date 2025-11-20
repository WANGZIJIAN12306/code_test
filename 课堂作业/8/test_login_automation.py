# test_login_automation.py: Pytest + Selenium 自动化脚本

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service 

BASE_URL = "http://127.0.0.1:5000/"

# 定义错误信息元素的 CSS Selector，方便代码复用
ERROR_SELECTOR = "p[style='color: red;']"

@pytest.fixture(scope="module")
def driver():
    """Pytest Fixture: 负责初始化和关闭浏览器"""
    
    # --------------------------------------------------------------------------------
    # !! 路径修正 !! 使用相对路径，只要文件在同一个目录即可。
    CHROME_DRIVER_PATH = "chromedriver.exe" 
    # --------------------------------------------------------------------------------
    
    service = Service(executable_path=CHROME_DRIVER_PATH)
    
    try:
        # 使用 Service 对象初始化 Chrome 驱动
        d = webdriver.Chrome(service=service) 
    except Exception as e:
        print(f"\n--- 错误: 启动浏览器失败。请检查路径是否正确。--- 错误详情: {e}")
        raise
        
    d.implicitly_wait(10) # 隐式等待
    yield d # 运行测试
    d.quit() # 测试完成后关闭浏览器

# --- TC-001: 正常登录 ---
def test_tc001_successful_login(driver):
    """测试用例 TC-001: 使用正确凭证登录"""
    driver.get(BASE_URL)
    
    # 1. 输入正确的用户名和密码
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("123456")
    
    # 2. 点击登录按钮
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    
    # 3. 断言：验证页面是否跳转到成功页面 (预期结果)
    wait = WebDriverWait(driver, 5)
    welcome_header = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "h1"))
    )
    
    # 验证欢迎信息 (断言)
    assert "登录成功" in welcome_header.text
    print("\nTC-001 正常登录测试通过!")

# --- TC-002: 密码错误 ---
def test_tc002_wrong_password(driver):
    """测试用例 TC-002: 使用错误密码登录"""
    driver.get(BASE_URL)
    
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("000000") # 错误密码
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    
    # 4. 断言：验证错误信息 (预期结果)
    wait = WebDriverWait(driver, 5)
    error_message = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ERROR_SELECTOR))
    )
    
    assert "用户名或密码错误" in error_message.text
    assert BASE_URL in driver.current_url
    print("\nTC-002 密码错误测试通过!")

# --- TC-003: 用户名错误 ---
def test_tc003_wrong_username(driver):
    """测试用例 TC-003: 使用错误用户名登录"""
    driver.get(BASE_URL)
    
    driver.find_element(By.NAME, "username").send_keys("guest") # 错误用户名
    driver.find_element(By.NAME, "password").send_keys("123456")
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    
    # 4. 断言：验证错误信息 (预期结果)
    wait = WebDriverWait(driver, 5)
    error_message = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ERROR_SELECTOR))
    )
    
    assert "用户名或密码错误" in error_message.text
    assert BASE_URL in driver.current_url
    print("\nTC-003 用户名错误测试通过!")

# --- TC-004: 字段为空 ---
def test_tc004_empty_fields(driver):
    """测试用例 TC-004: 字段留空"""
    driver.get(BASE_URL)
    
    # 留空密码
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("") 
    driver.find_element(By.XPATH, "//input[@type='submit']").click()
    
    # 4. 断言：验证错误信息 (预期结果)
    wait = WebDriverWait(driver, 5)
    error_message = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ERROR_SELECTOR))
    )
    
    # 验证 Flask App 返回的特定空字段错误信息
    assert "请输入用户名和密码" in error_message.text
    assert BASE_URL in driver.current_url
    print("\nTC-004 字段为空测试通过!")