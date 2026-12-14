import numpy as np
import pandas as pd

file_path = "C:/Users/USER/OneDrive/py_learn/pythonProject1/IMDB-Movie-Data.csv"
df = pd.read_csv(file_path)
print(df)
print(df.info())
print(df.head(1))

# 获取导演的人数

# 获取人数的列表
director_list = df['Director'].tolist()
print(director_list)
print(len(set(director_list)))  # 将列表变为集合统计集合的长度便是总的导演人数

# unique 其他方法
print(len(df['Director'].unique()))

# 获取演员的人数
print(df['Actors'])
Actors_list = df['Actors'].str.split(",").tolist()
print(Actors_list)
# 方法一
act = []
for ac_list in Actors_list:
    for ac in ac_list:
        act.append(ac)
print(act)
print(set(act))
print(len(act))
print(len(set(act)))

# print(len(df['Actors'].unique()))

# 方法二
temp_list = [i for j in Actors_list for i in j]
print(temp_list)
print(len(set(temp_list)))

# 方法三
tem_array = np.array(temp_list).flatten()  # 降维处理
print(tem_array)
print(len(np.unique(tem_array)))
