import sqlite3

#connect to sqlite database (or create it if it doesn't exist)
conn=sqlite3. connect('student_database.db')
cursor=conn.cursor()

#create table for student information
cursor.execute('''CREATE TABLE IF NOT EXISTS students
(studentid INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
subject1 INTEGER,
subject2 INTEGER,subject3 INTEGER,
subject4 INTEGER,

subject5 INTEGER,
totalmarks INTEGER,
percentage REAL,grade TEXT)''')

#input student name and mark for subjects
name=input("enter student's name:")
subject1=int(input("enter marks for subject1:"))
subject2=int(input("enter marks for subject2:"))
subject3=int(input("enter marks for subject3:"))
subject4=int(input("enter marks for subject4:"))
subject5=int(input("enter marks for subject5:"))
#calculate total marks and percentage
totalmarks = subject1+subject2+subject3+subject4+subject5
percentage = totalmarks/5

#determine the grade based on percentage
if percentage>=80:
    grade='A'
elif percentage>=70:
    grade='B'
elif percentage>=60:
    grade='C'
elif percentage>=40:
    grade='D'
else:
    grade='E'

#insert data into database
cursor.execute('''INSERT INTO students
                   (name,subject1,subject2,subject3,subject4,subject5,totalmarks,percentage,grade)
                   VALUEs(?,?,?,?,?,?,?,?,?)''',
                   (name,subject1,subject2,subject3,subject4,subject5,totalmarks,percentage,grade))

#commit changes to the database
conn.commit()

#display the entered data
cursor=conn.execute("select*from students")

for row in cursor:
    print(row)

#close the database connection
conn.close()

               
