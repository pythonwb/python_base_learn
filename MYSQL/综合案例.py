import os
# 读取需要插入的数据集
from file_dfine import TextFileReader, JsonFileReader
from data_dfine import Record
from pymysql import Connect

txt_read = TextFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年1月销售数据.txt")
json_read = JsonFileReader("C:/Users/USER/OneDrive/py_learn/资料/第13章资料/2011年2月销售数据JSON.txt")

Jan_data: list[Record] = txt_read.read_data()
Feb_data: list[Record] = json_read.read_data()
# 将2个月的数据合并成为一个list
all_data: list[Record] = Jan_data + Feb_data
print(all_data)
# 连接数据库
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

# 批量插入数据
for record in all_data:
    sql = f"insert into orders " \
          f"values ('{record.date}','{record.order_id}',{record.money},'{record.province}'"
    # print(sql)
    cursor.execute(sql)
# 关闭数据库
conn.close()
