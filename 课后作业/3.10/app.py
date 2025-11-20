# file: app.py (简化版，模拟数据库写入延迟)

from flask import Flask, request, jsonify
import time

app = Flask(__name__)
# 假设的简单“数据库”用于存储用户
USERS = {}

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # 1. 模拟 I/O 延迟和数据库写入瓶颈（150ms）
    time.sleep(0.15) 
    
    if username in USERS:
        return jsonify({"error": "用户已存在"}), 409

    USERS[username] = {"password": password}
    
    # 2. 返回成功的响应
    return jsonify({"success": True, "user": username}), 201

if __name__ == '__main__':
    app.run(port=5000)