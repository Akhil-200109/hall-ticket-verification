import sqlite3

# Connect to the database (creates the file if it doesn't exist)
conn = sqlite3.connect('student.sqlite')
cursor = conn.cursor()

# Create the table
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    regno TEXT,
    branch TEXT,
    centre TEXT
)
''')

# Commit the changes and close the connection
conn.commit()
conn.close()
