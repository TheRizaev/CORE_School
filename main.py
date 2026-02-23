from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import sqlite3

app = FastAPI(title="API Онлайн-школы")

def get_db_connection():
    conn = sqlite3.connect("school.db")
    conn.row_factory = sqlite3.Row 
    return conn

class CourseCreate(BaseModel):
    title: str
    description: str
    author_id: int

# ВАЖНО: Мы удалили блок @app.get("/") с RedirectResponse, 
# так как теперь корень сайта будет обрабатываться статикой.

@app.get("/courses")
def get_all_courses():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, author_id FROM courses")
    courses = cursor.fetchall()
    conn.close()
    return {"courses": courses}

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

# ИЗМЕНЕНИЕ ЗДЕСЬ: Меняем "/ui" на "/"
# Это говорит FastAPI: всё, что лежит в папке frontend, доступно прямо на главной странице.
# Файл index.html будет открываться автоматически благодаря html=True
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")