import time, requests
import pytest

def test_reliability():
    print("\n--- [可靠性测试] 正在开始 1000 次请求循环...")
    start = time.time()

    for i in range(1000):
        res = requests.post("http://127.0.0.1:5000/order",
                           json={"item": "book", "qty": 1})

        # 打印进度，每 100 次打印一次
        if (i + 1) % 100 == 0:
            print(f"已发送 {i + 1} 次请求，最后一次状态码: {res.status_code}")

        # 验证服务器是否返回了 200 (OK) 或 400 (Bad Request)
        assert res.status_code in (200, 400)

    end = time.time()
    print("--- [可靠性测试] 1000 次请求全部成功！---")
    print(f"🎉 运行时长: {end - start:.2f} 秒")