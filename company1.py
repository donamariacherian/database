import pymysql
# con=pymysql.connect(user="root",password="root",host="localhost")
# #connecting to mysql server
# print(con)
# c=con.cursor()#creating cursor object for executing sql commands
# c.execute('create database company')
# print("database file created")
con=pymysql.connect(user="root",password="root",host="localhost",database="company")
c=con.cursor()
# c.execute('''create table company(empid int primary key,name varchar(20),age int,place varchar(20),
#           gender varchar(20),salary int)''')
# print("table created successfully")

# c.execute('''insert into company values(101,'anu',24,'ekm','female',30000),
#           (102,'amal',23,'tvm','male',40000),
#            (103,'arun',22,'ekm','male',20000)''' )
# con.commit()
# print("inserted data successfully")

# c.execute('select * from company')
# k=c.fetchall()
# print(k)

i=int(input('enter id'))
n=input('enter name')
a=int(input('enter age'))
p=input('enter place')
g=input('enter gender')
s=int(input('ennter salary'))
c.execute('insert into company values(%s,%s,%s,%s,%s,%s)',(i,n,a,p,g,s))
con.commit()
print("data inserted successfully")