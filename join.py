from venv import create

import pymysql

# con = pymysql.connect(user="root", password="root", host="localhost")
# c=con.cursor()
# c.execute('create  database shop')
# print('database file created')
con=pymysql.connect(user="root",password="root",host="localhost",database="shop")
c=con.cursor()
# c.execute('create table product(pid int primary key,pname varchar(20),price int)')
# print('table1 created successfully')

# c.execute('create table order_details(order_id int primary key,pid int,quantity int,ordered_date date,foreign key(pid) references product(pid))')
# print('table2 created successfully')

c.execute('INSERT INTO product VALUES (1, "productA", 200), (2, "productB", 300), (3, "productC", 500), (4, "productD", 1000)')
c.execute('INSERT INTO order_details VALUES (100301, 2, 2, "2025-10-12"), (100302, 3, 4, "2025-10-16")')
con.commit()
print("Data inserted successfully")
