import os
from pymysql import Connect



# 构建MySQL数据库的连接
conn = Connect(
    host='localhost',  # 主机名(IP)
    port=3306,  # 端口
    user="root",  # 账户名
    password=os.environ['DB_PASSWORD']  # 密码

)
print(conn.get_server_info())

# 执行非查询性质sql
cursor = conn.cursor()       # 获取游标对象
# 选择数据库
conn.select_db('test')
# 执行SQL,
# cursor.execute("create table pytest (id int,name varchar(20));")

# 执行查询性质SQL
cursor.execute('select * from student')

select_query = cursor.fetchall()   # 结果以元组的形式存在
print(select_query)
for i in select_query:
    print(i)



# 关闭连接
# conn.close()
