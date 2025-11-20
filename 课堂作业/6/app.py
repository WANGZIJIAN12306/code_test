from flask import Flask, request, jsonify
import mysql.connector
import time

app = Flask(__name__)

# --- 数据库配置 ---
# !!! 重要：请根据您启动的 MySQL Docker 容器信息修改这些值 !!!
DB_CONFIG = {
    'user': 'root',           # 您的 MySQL 用户名
    'password': 'your_password', # 您的 MySQL 密码
    'host': '127.0.0.1',      # 数据库主机 (Docker 映射到本地的地址)
    'port': 3307,             # 数据库端口 (Docker 映射到本地的端口)
    'database': 'test_db'     # 您在数据库中创建的库名
}

# --- 模拟数据库表 ---
# 为了让这个例子能运行，您需要先在您的 'test_db' 数据库中创建这个表：
# CREATE TABLE inventory (
#    item VARCHAR(50) PRIMARY KEY,
#    qty INT
# );
# INSERT INTO inventory (item, qty) VALUES ('book', 10);
# --------------------


def get_db_connection():
    """尝试连接到数据库"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"数据库连接失败: {err}")
        return None

@app.route("/order", methods=["POST"])
def order():
    # 尝试连接数据库
    conn = get_db_connection()
    
    if conn is None:
        # 如果连接失败 (比如数据库被 'docker stop' 了)
        # 返回 503 服务不可用，这正是测试脚本所期望的 [cite: 609]
        return jsonify({"error": "数据库服务不可用"}), 503

    # 数据库连接成功，继续处理逻辑
    try:
        data = request.get_json()
        item = data.get("item")
        qty_ordered = data.get("qty", 1)

        cursor = conn.cursor(dictionary=True)
        
        # 1. 检查库存
        cursor.execute("SELECT qty FROM inventory WHERE item = %s FOR UPDATE", (item,))
        result = cursor.fetchone()
        
        if result is None:
            return jsonify({"error": "不存在的商品"}), 400
        
        current_qty = result['qty']

        # 2. 处理订单
        if current_qty < qty_ordered:
            return jsonify({"error": "库存不足"}), 400
        else:
            # 3. 更新库存
            new_qty = current_qty - qty_ordered
            cursor.execute("UPDATE inventory SET qty = %s WHERE item = %s", (new_qty, item))
            conn.commit()
            
            # 返回成功响应 [cite: 304]
            return jsonify({"success": True, "剩余库存": new_qty})

    except mysql.connector.Error as err:
        # 处理在事务执行期间可能发生的其他数据库错误
        conn.rollback()
        return jsonify({"error": f"数据库查询失败: {err}"}), 500
    except Exception as e:
        # 处理其他意外错误 (如 JSON 解析失败)
        conn.rollback()
        return jsonify({"error": f"服务器内部错误: {str(e)}"}), 500
    finally:
        # 确保连接被关闭
        if conn.is_connected():
            cursor.close()
            conn.close()

# 用于测试浏览器兼容性的登录页面示例（来自作业4.3.4） [cite: 492]
@app.route("/login")
def login_page():
    return "这是一个登录页面"

if __name__ == '__main__':
    # 确保您的 Flask 应用在测试脚本所期望的 5000 端口运行 [cite: 608]
    app.run(debug=True, port=5000)