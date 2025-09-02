import sqlite3

conn = sqlite3.connect("mydb.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXIST students (id INT PRIMARY KEY, name VARCHAR, age INT, major VARCHAR)")

cursor.execute("CREATE TABLE IF NOT EXIST courses (course_id INT PRIMARY KEY, course_name VARCHAR, instructor VARCHAR)")
