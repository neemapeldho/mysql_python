# # pip install mysql-connector-python >>> package install python(pip)

import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)
print(conn)
print("connected")

n = conn.cursor()

# n.execute("show databases")
# for i in n:
#     print(i)

# n.execute("create database python")
n.execute("use python")
# n.execut("create table table_1(id int auto_increment primary key,name varchar(50)")

query="insert into table_1(name)values(%s)"
value=("neema")
n.execute(query,value)
conn.commit()
conn.close()

#ddl,dml,dcl,tcl
#trigger,fuction





print("hello")
# import mysql.connector
# from mysql.connector import Error

# print("Starting the script...")

# try:
#     conn = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="root"
#     )
#     print("Connection object created")

#     if conn.is_connected():
#         print("✅ Connected to MySQL Server")

# except Error as e:
#     print("❌ Error while connecting to MySQL:", e)

# finally:
#     if 'conn' in locals() and conn.is_connected():
#         conn.close()
#         print("🔒 Connection closed.")
