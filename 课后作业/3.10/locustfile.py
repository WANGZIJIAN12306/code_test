# file: locustfile.py

from locust import HttpUser, task, between

class UserRegistration(HttpUser):
    # 用户在两次任务之间等待 1 到 3 秒
    wait_time = between(1, 3) 
    
    def on_start(self):
        """测试开始时执行"""
        self.user_count = 0

    @task(1) # 权重为 1
    def register_user(self):
        """模拟用户注册任务"""
        self.user_count += 1
        username = f"testuser_{self.user_count}"
        
        response = self.client.post(
            "/register", 
            json={"username": username, "password": "password123"},
            name="/register" # 统一命名，便于报告统计
        )
        # 简单断言：确保请求不是完全失败
        assert response.status_code in [201, 409], f"Unexpected status code {response.status_code}"