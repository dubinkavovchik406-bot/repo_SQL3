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
