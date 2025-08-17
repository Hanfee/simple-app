# 使用官方 Python 镜像作为基础镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /run/simple-app

# 拷贝依赖文件并安装依赖
COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

#打包web
npm install axios vue-router pinia

# 拷贝项目代码
COPY app /opt/brm

# 默认使用 uvicorn 启动服务
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

