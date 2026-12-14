import pandas as pd
import numpy as np
pd.set_option('display.max_columns', None)
file_path = "./books.csv"
df = pd.read_csv("C:/Users/USER/OneDrive/py_learn/pythonProject1/pandas/books.csv")
#print(df.head(1))
print(df.info())

# 删除缺失值
# df = df.dropna(subset='original_publication_year')
df1 = df[pd.notnull(df['original_publication_year'])]

print(df.info())
# 统计不同年份书的数量
grouped = df1.groupby(by='original_publication_year')['books_count'].sum()
print(grouped)
print("-"*88)
# 不同年份的书的平均评分情况
# 去除缺失值
df2 = df.dropna(subset='average_rating')

grouped2 = df2.groupby(by='original_publication_year')['average_rating'].apply(lambda x :x.sum()/x.count())  # 自定义玩法
grouped3 = df2.groupby(by='original_publication_year')['average_rating'].mean()
print(grouped2)
print("-"*88)
print(grouped3)