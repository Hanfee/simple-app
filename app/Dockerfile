# 使用官方 Python 3.12 镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 拷贝依赖文件并安装
COPY requirements.txt .
RUN pip install --upgrade pip \
#    && pip install --no-cache-dir -i https://mirrors.aliyun.com/pypi/simple/ \
#       --trusted-host mirrors.aliyun.com -r requirements.txt
&& pip install --no-cache-dir -r requirements.txt

# 拷贝整个应用代码
COPY . .

# 暴露端口
EXPOSE 8008

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8008", "--reload"]
