# 导入mysql驱动
import mysql.connector

conn = mysql.connector.connect(user='root', password='rootroot', database='zap')

# 运行查询
cursor = conn.cursor()
cursor.execute('select * from sys_user where user_id = %s', ('100',))
values = cursor.fetchall()
# print(values)
for value in values:
    print(value)
cursor.close()
conn.close()
