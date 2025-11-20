# 1. 使用官方 Python 3.9 镜像作为基础
FROM python:3.9-slim

# 2. 在容器内创建一个工作目录
WORKDIR /app

# 3. 复制依赖文件并安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. 复制你项目中的所有文件到容器的 /app 目录
COPY . .

# 5. 声明 Flask app 的入口
ENV FLASK_APP=app.py

# 6. 容器启动时运行的命令：启动 Flask 服务
# "0.0.0.0" 允许从外部访问
CMD flask init-db && flask run --host=0.0.0.0 --port=5000