import sqlite3
# Connect to the database
conn = sqlite3.connect('student.sqlite')
cursor = conn.cursor()

cursor.execute("INSERT INTO students VALUES ('RONI', '2019CS046', 'COMPUTER SCIENCE AND ENGINEERING',  'SBCE PATTOOR')")
cursor.execute("INSERT INTO students VALUES ('ROHIT', '2019CS045', 'COMPUTER SCIENCE AND ENGINEERING',  'SBCE PATTOOR')")
cursor.execute("INSERT INTO students VALUES ('MEERA', '2019CS033', 'COMPUTER SCIENCE AND ENGINEERING',  'SBCE PATTOOR')")

conn.commit()
conn.close()

