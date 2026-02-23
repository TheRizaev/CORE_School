from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles # Добавили импорт
import sqlite3

app = FastAPI(title="API Онлайн-школы")

def get_db_connection():
    conn = sqlite3.connect("school.db")
    conn.row_factory = sqlite3.Row 
    return conn

@app.get("/")
def read_root():
    return RedirectResponse(url="/ui")

@app.get("/courses")
def get_all_courses():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, author_id FROM courses")
    courses = cursor.fetchall()
    conn.close()
    return {"courses": courses}

# ВАЖНО: Эту строку добавляем в самый конец файла!
# Она говорит FastAPI: всё, что лежит в папке frontend, доступно по адресу /ui
app.mount("/ui", StaticFiles(directory="frontend", html=True), name="frontend")