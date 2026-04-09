from fastapi import FastAPI, HTTPException
import asyncpg
import os
import json

app = FastAPI()

# Получаем адрес БД из переменных окружения
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://myuser:mypassword@database:5432/mydb")

@app.on_event("startup")
async def startup():
    # Подключаемся к БД при запуске
    try:
        app.state.db = await asyncpg.connect(DATABASE_URL)
        # Создаем таблицу если её нет
        await app.state.db.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id SERIAL PRIMARY KEY,
                text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT NOW()
            )
        """)
        print("База данных подключена!")
    except Exception as e:
        print(f"Ошибка подключения к БД: {e}")

@app.on_event("shutdown")
async def shutdown():
    # Закрываем соединение с БД
    await app.state.db.close()

@app.get("/")
def root():
    return {"message": "Hello Docker! С Базой Данных!"}

@app.get("/health")
def health():
    return {"status": "OK"}

@app.post("/message/{text}")
async def add_message(text: str):
    # Добавляем сообщение в БД
    try:
        result = await app.state.db.fetchrow(
            "INSERT INTO messages (text) VALUES ($1) RETURNING id, text, created_at",
            text
        )
        return {"success": True, "message": dict(result)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/messages")
async def get_messages():
    # Получаем все сообщения из БД
    try:
        rows = await app.state.db.fetch("SELECT * FROM messages ORDER BY id DESC")
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    