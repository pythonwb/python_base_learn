import os

import pandas as pd
import numpy as np

file_path = "C:/Users/USER/OneDrive/py_learn/pythonProject1/IMDB-Movie-Data.csv"
df = pd.read_csv(file_path)
pd.set_option('display.max_columns', None)

# print(df)

# 统计电影的类型数量
temp_list = df['Genre'].str.split(",").tolist()  # 将Genre 进行分割,分割为列表,每一行的元素都被分割为小列表,共同组成一个[[]]形式的大列表

# 通过列表推导式获取全部的genre列表元素,通过set集合的性质进行去重,再转为列表
genre_list = list(set([i for j in temp_list for i in j]))
#
print(genre_list)

# 构建一个全为0 的数组,然后根据genre_list组合为一个DataFrame对象,行为df的行数,列为genre_lisr 元素构成
zeros_df = pd.DataFrame(np.zeros((df.shape[0], len(genre_list))), columns=genre_list)
print(zeros_df)
# 将原始temp_list(电影类型的列表)与zeros_df 进行比较,如果存在该类型就将此位置的类型元素变为1

# 给每个电影出现分类的位置赋值1
for i in range(df.shape[0]):
    print(temp_list[i])

    zeros_df.loc[i, temp_list[i]] = 1

print(zeros_df)
# 对数据进行求和
genre_sum = zeros_df.sum()

# groupby 分组

# 语法格式:df.groupby(分组依据)[数据来源].执行的操作

file_path = "../starbucks_store_worldwide.csv"

df = pd.read_csv(file_path)
print(df.info())
# 统计中国,美国的星巴克店铺数量
grouped = df.groupby(by='Country')
print(grouped)
print(type(grouped))
#
# for i in grouped:
#     print(type(i))  # 可以观察到grouped对象内部的元素类型为元组
#     print("-"*80)
#     print(i)


for i, j in grouped:  # 对元组对象进行迭代
    print(i, type(i))
    print("-" * 80)
    print(j, type(j))  # 以DataFrame对象的方式进行存储的
    print("-" * 80)



#  调用聚合方法
country_count = grouped['Brand'].count()
print(country_count)
print("-" * 80)
print(country_count["US"])
print("-" * 80)
print(country_count["CN"])

df = pd.read_csv('../learn_pandas.csv')
print(df.head(10))



