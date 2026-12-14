import os
from pymysql import Connect
import pandas as pd

# 构建数据库的链接
conn = Connect(
    host='localhost',  # 主机名(IP)
    port=3306,  # 端口
    user="root",  # 账户名
    password=os.environ['DB_PASSWORD']  # 密码

)
print(conn.get_server_info())

# 建立游标对象
cursor = conn.cursor()

# 选择数据库

conn.select_db('mydb')

cursor.execute('show tables')

# select_query = cursor.fetchall()
# print(select_query)
# 插入数据
# 新建一个Dataframe 用于测试
df = pd.DataFrame({'pref_name': ['德岛', '香川', '爱媛', '高知', '福冈', '佐贺', '长崎', '东京', '群马'],
                   'population': [100, 200, 150, 200, 300, 100, 200, 400, 50]

                   })
print(df)

# 遍历df的每一行数据，然后插入到数据库中
# 获取df每一行的数据
try:
    for i in df.values.tolist():
        print(i)
        cursor.execute("insert into poptb1 values(%s,%s)", i)

except Exception as e:
    # 回滚事务
    conn.rollback()
    print(e)

# 确认提交
conn.commit()

# 关闭游标
cursor.close()
