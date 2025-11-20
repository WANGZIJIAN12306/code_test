# file: app.py
from flask import Flask, request, jsonify  # <-- 修正 1: 在这里添加 request 和 jsonify

app = Flask(__name__)

# ... (保留您之前的 /order 路由) ...

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.json.get("username")
        
        # 一个非常不安全的登录检查...
        if username == "' OR '1=1--'":
             return jsonify({"error": "不应登录成功"}), 500
        
        # 正常的、安全的代码...
        if "'" in username:
             return jsonify({"error": "无效的用户名"}), 400
        
        return jsonify({"success": True})  # <-- 修正 2: 这一行应该缩进在 "if POST" 内部

    # import jsonify  <-- 修正 3: 删除这一行
    
    # GET 请求（用于 Selenium 作业）
    return "这是一个登录页面"