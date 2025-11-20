import pytest
import requests
import multiprocessing
import time
from app.checkout_service import app 

# --- 【这就是修复方法】 ---
# 我们把 run_server 移到文件的顶层（全局作用域）
# 这样 Windows 的 multiprocessing 就能“打包”它了
def run_server():
    app.run(port=5000)
# ------------------------

# fixture 现在使用顶层的 run_server 函数
@pytest.fixture(scope="module", autouse=True)
def live_server():
    # 导致错误的那个嵌套函数现在不见了
    
    server_process = multiprocessing.Process(target=run_server)
    server_process.start()
    time.sleep(1) # 等待服务启动
    yield
    server_process.terminate() # 所有测试跑完后自动关闭

# 您的所有测试用例保持不变
BASE_URL = "http://127.0.0.1:5000/checkout"

def test_checkout_single_item():
    """测试：正常情况 - 单个商品（来自幻灯片示例）"""
    data = {"items": [{"price": 20, "quantity": 3}]}
    res = requests.post(BASE_URL, json=data)
    assert res.status_code == 200
    assert res.json()["total"] == 60
    assert res.json()["status"] == "ok"

def test_checkout_multiple_items():
    """测试：正常情况 - 多个商品"""
    data = {"items": [{"price": 10, "quantity": 2}, {"price": 5, "quantity": 1}]}
    res = requests.post(BASE_URL, json=data)
    assert res.status_code == 200
    assert res.json()["total"] == 25 # (10*2 + 5*1 = 25)

def test_checkout_empty_cart():
    """测试：异常情况 - 空购物车"""
    data = {"items": []}
    res = requests.post(BASE_URL, json=data)
    assert res.status_code == 400
    assert res.json()["error"] == "empty cart"

def test_checkout_no_items_key():
    """测试：异常情况 - 没有 items 键"""
    data = {} 
    res = requests.post(BASE_URL, json=data)
    assert res.status_code == 400
    assert res.json()["error"] == "empty cart"

def test_security_string_price():
    """测试：安全/健壮性 - 价格是字符串"""
    # 服务代码没处理这个，会崩溃，返回 500 错误
    # 我们测试 500，就是为了证明发现了这个安全缺陷
    data = {"items": [{"price": "ten", "quantity": 1}]}
    res = requests.post(BASE_URL, json=data)
    assert res.status_code == 500