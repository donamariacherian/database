# Create a database file school.db
#
# create a table Student with fields roll_no(pk),name,age,gender,course,mark
#
# write a menu driven code
#
#                     1.Insert Student details
#                     2.Read all student details
#                     3.search a student by rollno
#                     4.update the mark of a student
#                     5.Delete a student record
#                     6.Exit
import sqlite3
con=sqlite3.connect('school.db')
# print("database created")

k=con.execute('create table if not exists student(rollno int primary key,name varchar(20),age int,gender varchar(20),course varchar(20),mark int)')
print("table created")

def insertion():
    r=int(input("enter roll number:"))
    n=input("enter name:")
    a=int(input("enter the age of student:"))
    g=input("enter the gender of student:")
    c=input("enter the course of student:")
    m=int(input("enter the mark of student:"))
    con.execute('insert into student(rollno,name,age,gender,course,mark) values(?,?,?,?,?,?)', (r,n,a,g,c,m))
    con.commit()
    print("data inserted")

def readstudent():
   k= con.execute('select * from student')
   print(k.fetchall())

def searchstudent():
    r=int(input("enter roll number of student"))
    k=con.execute('select * from student where rollno=?',(r,))
    print(k.fetchall())


def update():
    r=int(input("enter rollnumber:"))
    m=int(input("enter the mark:"))
    k=con.execute('update student set mark=? where rollno=?',(m,r))
    con.commit()
    print("updated")

def delete():
   r=int(input("enter roll no:"))
   k=con.execute('delete from student where rollno=?',(r,))
   con.commit()
   print("deleted")




while True:
    print("MENU DRIVEN OPERATIONS")
    print("1.Insert Student details")
    print("2.Read all student details")
    print("3.search a student by rollno")
    print("4.update the mark of a student")
    print("5.Delete a student record")
    print("6.Exit!!")
    ch=int(input("enter your choice:"))
    if ch==1:
        insertion()
    elif ch==2:
        readstudent()
    elif ch==3:
        searchstudent()
    elif ch==4:
        update()
    elif ch==5:
        delete()
    elif ch==6:
        print("exit!!!")
    else:
        pass