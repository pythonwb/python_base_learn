import os
import pandas as pd
import time
from pymysql import connect
from multiprocessing import Process
from sqlalchemy import create_engine

# 建立数据库链接
conn = connect(
    host='localhost',  # IP地址,此处为本地
    port=3306,  # 端口号
    user='root',
    password=os.environ['DB_PASSWORD'],
    database='gyl'  # 数据库名称
)
engine = create_engine(os.environ['DATABASE_URL'])  # 的数据库连接信息

# 创建一个函数用来批量插入传入的df数据
def insert_table(df: pd.DataFrame, table_name):
    try:
        df.to_sql(table_name, con=engine, if_exists='append', index=False)
    except Exception as e:
        print(f"插入数据时发生错误,错误信息为{e}")

if __name__ == '__main__':
    print("主进程开启")

    # 使用pandas读取本地数据
    df = pd.read_csv('ODS_旺店通_单品销售日汇总.csv',dtype=str)
    print(df.columns)
    start_time=time.time()
    insert_table(df,'单品销售日汇总')

    print(f"所有数据插入完毕,用时{time.time() - start_time}")
# 所有数据插入完毕,用时18.86264133453369