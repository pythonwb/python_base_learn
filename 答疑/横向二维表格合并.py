import pandas as pd

df1 = pd.read_excel('C:/Users/USER/OneDrive/py_learn/pythonProject1/答疑/示例文件/df1.xlsx')
df2 = pd.read_excel('C:/Users/USER/OneDrive/py_learn/pythonProject1/答疑/示例文件/df2.xlsx')
print(df1)
print(df2)
# 构建两个df 的不同姓名的一个集合
# select1 = df1[['姓名1','姓名2']].apply(lambda x:x.str.split(',').to_list())
# select2 = df2[['姓名1','姓名2']].apply(lambda x:x.str.split(',').to_list())
select1 = df1[['姓名1', '姓名2']].applymap(lambda x: set(x.split('，'))) # 此处的分割符号为中文逗号
select2 = df2[['姓名1', '姓名2']].applymap(lambda x: set(x.split('，')))
print(select1)

print(select2)

# 构造一个基于索引的布尔序列
selected = (select1 == select2).all(1)
print(selected)
# 0    False
# 1    False
# 2    False
# 基于上面的布尔序列对数据进行筛选,因为都是基于原始表的索引建立的布尔序列,所以可以直接使用

print(df1[selected])
print(df2[selected])
print("-"*88)
df3 = df1[selected].loc[:,'组别':].join(df2[selected]['选修'])
print(df3)