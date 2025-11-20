import os
import time
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import OperationalError

# --- 1. 初始化应用和数据库 ---
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_POOL_PRE_PING'] = True

db = SQLAlchemy(app)


# --- 2. 定义数据库模型（表结构） ---
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item = db.Column(db.String(80), nullable=False)
    qty = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Order {self.item}>'


# --- 3. 修复：使用 CLI 命令来初始化数据库 ---
# 这是一个在 Flask 启动时运行的自定义命令
@app.cli.command("init-db")
def init_db_command():
    """Waits for DB to be ready and creates tables."""
    retries = 10
    print("Attempting to connect to database...")
    while retries > 0:
        try:
            # 我们必须在 app context 内部操作
            with app.app_context():
                db.create_all()
            print("Database tables created successfully.")
            return  # 成功后退出
        except OperationalError:
            print(f"Database not ready yet, {retries} retries left...")
            retries -= 1
            time.sleep(3)  # 等待 3 秒后重试

    print("FATAL: Failed to create database tables after all retries.")
    # 如果失败，抛出异常让容器崩溃
    raise Exception("Could not connect to database.")


# --- 4. 定义 /order 路由（API 接口） ---
@app.route('/order', methods=['POST'])
def create_order():
    try:
        data = request.get_json()
        if not data or 'item' not in data or 'qty' not in data:
            return jsonify({"error": "Missing item or qty"}), 400

        new_order = Order(item=data['item'], qty=data['qty'])
        db.session.add(new_order)
        db.session.commit()

        return jsonify({"message": f"Order for '{new_order.item}' created!"}), 200

    except OperationalError as e:
        db.session.rollback()
        app.logger.error(f"Database connection error: {e}")
        return jsonify({"error": "Database is temporarily unavailable"}), 503

    except Exception as e:
        db.session.rollback()
        app.logger.error(f"An unexpected error occurred: {e}")
        return jsonify({"error": "An internal server error occurred"}), 500
