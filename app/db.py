# -*- coding: utf-8 -*-
"""
-------------------------------------------------
   File Name：     db
   Description :
   date：          2025/8/2
-------------------------------------------------
   Change Activity:
                   2025/8/2:
-------------------------------------------------
"""

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# 数据库文件路径（当前目录下）
SQLITE_DB_URL = "sqlite:///./test.db"

# 创建引擎
engine = create_engine(SQLITE_DB_URL, connect_args={"check_same_thread": False})

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# ORM 基类
Base = declarative_base()

