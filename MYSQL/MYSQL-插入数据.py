import os
from pymysql import Connect

conn = Connect(
    host='localhost',
    port=3306,
    user="root",
    password=os.environ['DB_PASSWORD'],
    autocommit=True  # 此处如果设置为TRUE 后面就会自动提交确认
)

# 建立游标
cursor = conn.cursor()

# 选择数据库
conn.select_db('test')

# 插入数据
cursor.execute("insert into  student values (10021,'王宝强',35,'男') ,(10022,'张飞',66,'男') ,(10024,'貂蝉',18,'女')")
# 对插入结果进行确认
conn.commit()

# 关闭连接
conn.close()
