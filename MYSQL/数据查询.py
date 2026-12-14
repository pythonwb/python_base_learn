import os
from pymysql import Connect
conn = Connect(host='localhost',
               port=3306,
               user='root',
               password=os.environ['DB_PASSWORD'],
               autocommit=True
               )
# 建立游标
cursor = conn.cursor()
# 使用数据库
conn.select_db('py_sql')

# 查询数据
query = cursor.execute('select * from orders')
# 读取结果
result = cursor.fetchall()
# print(result)
f = open('./回写.txt','w')
for r in result:
    for i in range(4):
        print(r[i])
        f.write(f"{str(r[i])}','")
    f.write(f"\n")


f.close()
