# app.py: 简单 Flask 登录应用
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)
USERS = {"admin": "123456"} # 预设的正确用户名和密码

LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head><title>Login Page</title></head>
<body>
    <h1>Web Login Test</h1>
    {% if message %}
        <p style="color: red;">{{ message }}</p>
    {% endif %}
    <form method="POST" action="{{ url_for('login') }}">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="登录">
    </form>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(LOGIN_HTML, message=None)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return render_template_string(LOGIN_HTML, message="请输入用户名和密码") # 对应 TC-004

    if username in USERS and USERS[username] == password:
        return redirect(url_for('welcome'))
    else:
        return render_template_string(LOGIN_HTML, message="用户名或密码错误") # 对应 TC-002, TC-003

@app.route('/welcome')
def welcome():
    return "<h1>登录成功! 欢迎回来, Admin!</h1>"

if __name__ == '__main__':
    app.run(debug=True)