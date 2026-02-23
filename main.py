from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel # Добавили импорт для создания схем данных
import sqlite3

app = FastAPI(title="API Онлайн-школы")

def get_db_connection():
    conn = sqlite3.connect("school.db")
    conn.row_factory = sqlite3.Row 
    return conn

# Создаем схему того, какие данные мы ждем от пользователя
class CourseCreate(BaseModel):
    title: str
    description: str
    author_id: int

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

# НОВЫЙ ЭНДПОИНТ: обработка создания курса
@app.post("/courses")
def create_course(course: CourseCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO courses (title, description, author_id) VALUES (?, ?, ?)",
        (course.title, course.description, course.author_id)
    )
    conn.commit()
    conn.close()
    return {"status": "success", "message": "Курс успешно добавлен!"}

# Монтирование статики всегда в конце
app.mount("/ui", StaticFiles(directory="frontend", html=True), name="frontend")