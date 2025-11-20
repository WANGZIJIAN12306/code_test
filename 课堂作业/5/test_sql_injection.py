# file: test_sql_injection.py
import requests

def test_sql_injection():
    url = "http://127.0.0.1:5000/login"
    payload = {"username":
               "' OR '1=1--'", "password": "xxx"}
    res = requests.post(url, json=payload)

    # 测试的目标是确保服务器返回了错误 (400)
    # 并且没有意外登录 (不是 200 OK)
    assert res.status_code == 400 or "error" in res.text.lower()