import os
from sqlalchemy import create_engine
import pandas as pd

# 构建数据库的连接对象,当使用pd.to_sql 插入MySQL数据库时,该方法默认使用的是SQLite数据库连接，因此需要使用SQLAlchemy来创建MySQL连
engine = create_engine(os.environ['DATABASE_URL'])
conn = engine.connect()

# # 插入数据
# # 新建一个Dataframe 用于测试
# df = pd.DataFrame({'pref_name': ['德岛', '香川', '爱媛', '高知', '福冈', '佐贺', '长崎', '东京', '群马'],
#                    'population': [100, 200, 150, 200, 300, 100, 200, 400, 50]
#                    })
# print(df)
#
# # 将df 插入到 'poptb1'表中
# # name :写入的表名,con 数据库连接对象
#
# df.to_sql(name='poptb1', con=conn, if_exists='replace', index=False)  # fail '不存储' ,replace '替换' append '追加'
#
# # 查询数据
#
# sql_query = pd.read_sql('select * from poptb1', conn)
# print(sql_query)
#
# conn.close()

# 如果数据量过大 ，可以分批插入,将df 分成多个数据表
df = pd.read_excel(r"C:\Users\USER\OneDrive\单品销售汇总数据.xlsx")
# print(df)
# 每一次插入一万条
try:
    for i in range(0,len(df),10000):
        tem_df = df.iloc[:i]
        tem_df.to_sql(name='test',con=conn,if_exists='append',index=False)
except Exception as e:
    # 如果遇到错误就回滚数据
    conn.rollback()
    print(e)


# 提交事务
conn.commit()

# 查询数据
sql_query = pd.read_sql('select * from test limt 10',con=conn)
print(sql_query)