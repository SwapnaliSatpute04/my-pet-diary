import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "2002",
    database = "petdiary"
)

cursor = conn.cursor()
cursor.execute("SELECT * FROM pets")
rows = cursor.fetchall()
print(rows)

conn.close()
