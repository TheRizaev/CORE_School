import sqlite3

def init_db():
    # Подключаемся к файлу базы данных (он создастся автоматически)
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    # Создаем таблицу пользователей (студенты и учителя)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('student', 'teacher', 'admin'))
    )
    """)

    # Создаем таблицу курсов
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS courses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        author_id INTEGER,
        FOREIGN KEY (author_id) REFERENCES users (id)
    )
    """)

    # Создаем таблицу уроков
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS lessons (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER,
        title TEXT NOT NULL,
        content TEXT,
        FOREIGN KEY (course_id) REFERENCES courses (id)
    )
    """)

    conn.commit()
    conn.close()
    print("База данных успешно инициализирована!")

if __name__ == "__main__":
    init_db()