import sqlite3

conn = sqlite3.connect("mydb.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS students (id INT PRIMARY KEY AUTOINCREMENT, name VARCHAR, age INT, major VARCHAR)")
cursor.execute("CREATE TABLE IF NOT EXISTS courses (id INT PRIMARY KEY AUTOINCREMENT, course_name VARCHAR, instructor VARCHAR)")
cursor.execute("""CREATE TABLE IF NOT EXISTS curses_student (
    course_id INT, student_id INT,
    PRIMARY KEY (course_id, student_id),
    FOREIGN KEY(student_id) REFERENCES students(id)
    FOREIGN KEY(course_id) REFERENCES courses(id) 
    )""")
conn.commit()

def create_student(name, age, major):
    try:
        query = "INSERT INTO students (name, age, major) VALUES (?, ?, ?)"

        cursor.execute(query, (name, age, major))
        conn.commit()
        print(f"Студент {name} - успішно доданий")
    except sqlite3.Error as Error:
        print(f"Помилка при додаванні студента {Error}")

def create_course(course_name, instructor):
    try:
        query = "INSERT INTO courses (course_name, instructor) VALUES (?, ?)"

        cursor.execute(query, (course_name, instructor))
        conn.commit()
        print(f"Курс {course_name} - успішно доданий")
    except sqlite3.Error as Error:
        print(f"Помилка при додаванні курса {course_name}, {Error}")
