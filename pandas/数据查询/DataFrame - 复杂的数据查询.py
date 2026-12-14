import numpy as np
import pandas as pd

#  pandas 取 行 列的注意对象
df = pd.read_excel('https://www.gairuo.com/file/data/dataset/team.xlsx')
df.to_excel('team.xlsx', index=False)
print(df)
print(type(df))

# at/iat 方法,用于取具体的值
print(f"四行Q1的值:{df.at[3, 'Q1']}")  # 取第四行Q1的值

# 如果name的列为索引
df = df.set_index('name')  # 将name 列设置为索引
# print(df)
#  取"Liver" Q1的值
print(f"Liver Q1的值:{df.at['Liver', 'Q1']}")

df = df.reset_index()  # 重置索引
# print(df)
# print(df.at['Liver', 'Q1'])
print(df.at[0, 'name'])  # 'Liver'
print(df.loc[0].at['name'])  # 'Liver

# 指定列的值 对应其他列的值
print(f"name列对应的'Arry'在team的值是{df.set_index('name').at['Arry', 'team']}")
print(f"name列对应的'Arry'在team的值是{df.set_index('name').team.at['Arry']}")

# iat 和 iloc 一样,仅支持数字索引
print(df.iat[4, 2])  # 65
print(df.loc[0].iat[1])  # E

#  获取数据.get方法
"""
.get 可以做类似字典的操作,如果无值就返回默认值(下例中设置为0)
格式为: df.get(key,default = None),
如果是DataFrame ,key需要传入列名返回的是此列的Series;
如果是Series ,需要传入索引,返回的是一个定值
"""
print(df.get('name', 0))  # 返回name这一列
print(df.get('namexx', 1))  # 找不到就返回1
print(df.name.get(99, 0))  # df.name 是一个Series对象,此时传入入索引会返回对应的值,"Ben"

# 数据截取 .truncate
"""
df.truncate(),可以对DataFrame 和Series 进行截取,
可以将索引传入before 和after参数,将这个区间的意外数据剔除
"""
print(df.truncate(before=2, after=5))  # 截取2,到5之间的数据
print(df.name.truncate(before=2, after=5))

# 索引选择器
"""
索引选择器 pd.IndexSlice
pd.IndexSlice 的使用方法类似于df.loc[] 切片中的方法，常用在多层索引中，以及需要指定应用范围（subset 参数）的函数中，特别是在链式方法中。
"""

print(df.loc[pd.IndexSlice[:, ['Q1', 'Q2']]])
# 变量化使用
idx = pd.IndexSlice
print(df.loc[idx[:, ['Q1', 'Q2']]])
print(df.loc[idx[:, 'Q1':'Q4'], :])  # 多索引


