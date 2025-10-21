import sqlite3

# Establish a connection (creates the file if it doesn't exist)
conn = sqlite3.connect("student.db")

# Initialize a cursor object to interact with the database
cur = conn.cursor()

# Create table if it hasn't been created already
cur.execute("""
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME TEXT,
    COURSE TEXT,
    SECTION TEXT,
    MARKS INTEGER
)
""")

# Define the insert command
insert_cmd = "INSERT INTO STUDENT (NAME, COURSE, SECTION, MARKS) VALUES (?, ?, ?, ?)"

# Sample student data
student_data = [
    ("Student1",  "Data Science", "A", 90),
    ("Student2",  "Data Science", "B", 100),
    ("Student3",  "Data Science", "A", 86),
    ("Student4",  "DEVOPS", "A", 50),
    ("Student5",  "DEVOPS", "A", 35),
    ("Student6",  "Machine Learning", "B", 92),
    ("Student7",  "Machine Learning", "A", 81),
    ("Student8",  "Cyber Security", "A", 75),
    ("Student9",  "Cyber Security", "B", 68),
    ("Student10", "Cloud Computing", "A", 83),
    ("Student11", "Cloud Computing", "B", 91),
    ("Student12", "Data Science", "C", 77),
    ("Student13", "AI Engineering", "A", 95),
    ("Student14", "AI Engineering", "B", 87),
    ("Student15", "Data Analytics", "A", 89),
    ("Student16", "Data Analytics", "B", 72),
    ("Student17", "Machine Learning", "C", 66),
    ("Student18", "DEVOPS", "B", 60),
    ("Student19", "AI Engineering", "C", 78),
    ("Student20", "Cyber Security", "C", 84)
]

# Insert multiple records at once
cur.executemany(insert_cmd, student_data)

# Commit the transaction to make changes permanent
conn.commit()

# Fetch and display the entire STUDENT table content
records = cur.execute("SELECT * FROM STUDENT")

for entry in records:
    print(entry)

# Properly close the connection to free resources
if conn:
    conn.close()
