import sqlite3
con=sqlite3.connect('mydb.db')
# print("database created successfully")

# k=con.execute('create table person(name varchar(20),age int)')
# print("table created")

#insertion dynamically
# n=input("enter the name:")
# a=int(input("enter the age"))
# con.execute('insert into person(name,age) values(?,?)',(n,a))
# con.commit()
# print("data inserted")

#read operation dynamically
n=input("enter the name:")
k=con.execute('select * from person where name=?',(n,))
print(k.fetchall())