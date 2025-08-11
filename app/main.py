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
import sqlite3
from typing import List, Optional

from fastapi import FastAPI, HTTPException
from fastapi import Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from .db import SessionLocal
from .models import User

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 前后端分离必须加
    allow_methods=["*"],
    allow_headers=["*"],
)
# SQLite database initialization
db_file = "example.db"
templates = Jinja2Templates(directory="app/templates")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        ''')
        conn.commit()


init_db()


# Pydantic models
class Item(BaseModel):
    name: str
    description: Optional[str] = None


class ItemOut(Item):
    id: int


# CRUD API
@app.post("/items/", response_model=ItemOut)
def create_item(item: Item):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO items (name, description) VALUES (?, ?)", (item.name, item.description))
        conn.commit()
        item_id = cursor.lastrowid
    return {"id": item_id, **item.dict()}


@app.get("/items/", response_model=List[ItemOut])
def read_items():
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM items")
        rows = cursor.fetchall()
        return [ItemOut(id=row[0], name=row[1], description=row[2]) for row in rows]


@app.get("/items/{item_id}", response_model=ItemOut)
def read_item(item_id: int):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM items WHERE id = ?", (item_id,))
        row = cursor.fetchone()
        if row:
            return ItemOut(id=row[0], name=row[1], description=row[2])
        raise HTTPException(status_code=404, detail="Item not found")


@app.put("/items/{item_id}", response_model=ItemOut)
def update_item(item_id: int, item: Item):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE items SET name = ?, description = ? WHERE id = ?",
                       (item.name, item.description, item_id))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **item.dict()}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    with sqlite3.connect(db_file) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Item not found")
    return {"detail": "Item deleted successfully"}


@app.get("/users")
def read_users(request: Request, db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [
        {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "created_at": user.created_at
        } for user in users
    ]