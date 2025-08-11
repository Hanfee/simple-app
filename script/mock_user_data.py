# -*- coding: utf-8 -*-
"""
-------------------------------------------------
   File Name：     mock_user_data
   Description :
   date：          2025/8/2
-------------------------------------------------
   Change Activity:
                   2025/8/2:
-------------------------------------------------
"""

import sqlite3
from datetime import datetime
from faker import Faker

def import_sql_file(db_path, sql_file_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    with open(sql_file_path, 'r', encoding='utf-8') as f:
        sql = f.read()

    cursor.executescript(sql)  # executescript 支持执行多条 SQL 语句

    conn.commit()
    cursor.close()
    conn.close()
    print("SQLite 导入完成！")
def insert_users(db_path, users):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    sql = """
    INSERT INTO users (username, email, password_hash, created_at)
    VALUES (?, ?, ?, ?)
    """

    for user in users:
        cursor.execute(sql, (
            user['username'],
            user['email'],
            user['password_hash'],
            user.get('created_at', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        ))

    conn.commit()
    cursor.close()
    conn.close()
    print(f"成功插入 {len(users)} 条用户数据！")

if __name__ == "__main__":
    fake = Faker()
    sample_users = []
    for _ in range(50):  # 生成50条随机用户数据
        username = fake.user_name()
        email = fake.unique.email()
        # 这里密码用随机字符串模拟，真实项目请用密码哈希库处理
        password_hash = fake.sha256()
        created_at = fake.date_time_between(start_date='-2y', end_date='now').strftime('%Y-%m-%d %H:%M:%S')
        sample_users.append({
            "username": username,
            "email": email,
            "password_hash": password_hash,
            "created_at": created_at
        })
    import_sql_file("../test.db", "../sql/simple-server.sql")
    insert_users('../test.db', sample_users)
