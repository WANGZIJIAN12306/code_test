# file: test_resilience.py
import requests, time, subprocess

def test_db_failure_recovery():
    # 停掉数据库(假设用docker-compose 起的MySQL)
    subprocess.run(["docker", "stop", "mysql_db"])
    time.sleep(2)
    
    # 尝试请求，此时应失败
    res = requests.post("http://127.0.0.1:5000/order", json={"item": "book",
    "qty": 1})
    
    # 系统要能识别出错
    assert res.status_code in (500, 503)

    # 恢复数据库
    subprocess.run(["docker", "start", "mysql_db"])
    time.sleep(5) # 等待数据库启动
    
    # 再次尝试请求，此时应成功
    res2 = requests.post("http://127.0.0.1:5000/order", json={"item": "book",
    "qty": 1})
    
    assert res2.status_code == 200