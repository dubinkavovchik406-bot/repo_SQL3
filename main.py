import sqlite3

conn = sqlite3.connect("mydb.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY AUTOINCREMENT, name VARCHAR, age INTEGER, major VARCHAR)")
cursor.execute("CREATE TABLE IF NOT EXISTS courses (id INTEGER PRIMARY KEY AUTOINCREMENT, course_name VARCHAR, instructor VARCHAR)")
cursor.execute("""CREATE TABLE IF NOT EXISTS curses_student (
    course_id INTEGER, student_id INTEGER,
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

def enroll_student_in_course(student_id, course_id):
    try:
        query = "INSERT INTO curses_student (course_id, student_id) VALUES (?, ?)"
        cursor.execute(query, (course_id, student_id))
        conn.commit()
        print(f"Студент {student_id} - успішно доданий на курс {course_id}")
    except sqlite3.Error as Error:
        print(f"Помилка при додаванні студента {student_id} на курс {course_id}, {Error}")

def read_students():
    try:
        query = "SELECT * FROM students"
        cursor.execute(query)
        students = cursor.fetchall()
        print("\nСписок студентів:")
        for student in students:
            print(f"id: {student[0]}, Ім'я: {student[1]}, Вік: {student[2]}, Спеціальність: {student[3]}")
    except sqlite3.Error as Error:
        print(f"Не вдалося вивести студентів, {Error}")

def update_student(student_id, new_name, new_age, new_major):
    try:
        query = "UPDATE students SET name = ?, age = ?, major = ? WHERE id = ?"
        cursor.execute(query, (new_name, new_age, new_major, student_id))
        conn.commit()
        print(f"Студент з id, {student_id}, оновлений")
    except sqlite3.Error as Error:
        print(f"Ошибка, {Error}")


is_work = True
while is_work == True:
    print("Write 1 if you want to exit exit")
    print("Write 2 if you want to add new student")
    print("Write 3 if you want to add new course")
    print("Write 4 if you want to enroll student to course")
    print("Write 5 if you want to read students")
    print("Write 6 if you want to update student")

    choise = int(input("Choose your option"))

    if choise == 1:
        is_work = False

    elif choise == 2:
        stud_name = input("Write the student name")
        stud_age = input("Write the student age")
        stud_major = input("Write the student major")
        create_student(stud_name, stud_age, stud_major)

    elif choise == 3:
        cour_name = input("Write the course name")
        instruct = input("Write the instructor")
        create_course(cour_name, instruct)

    elif choise == 4:
        stud_id = input("Write the student id")
        cour_id = input("Write the course id")
        enroll_student_in_course(stud_id, cour_id)

    elif choise == 5:
        print(read_students())

    elif choise == 6:
        stud_id = input("Write the student id")
        stud_name = input("Write the student name")
        stud_age = input("Write the student age")
        stud_major = input("Write the student major")
        update_student(stud_id, stud_name, stud_age, stud_major)

conn.close()
