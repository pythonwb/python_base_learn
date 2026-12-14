# 与DataFrame相关的循环和迭代有多种写法，包括使用iterrows方法、apply方法、iteritems方法等。下面我将分别举例说明这些写法：
import os

import pandas as pd
print(os.getcwd())

df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\pandas\team.xlsx')
df=df.head(5)
print(df)
'''
        name team  Q1  Q2  Q3  Q4
0      Liver    E  89  21  24  64
1       Arry    C  36  37  37  57
2        Ack    A  57  60  18  84
3      Eorge    C  93  96  71  78
4        Oah    D  65  49  61  86
'''
print("-"*50)
# 1. 使用iterrows方法：
# 使用iterrows方法遍历DataFrame的每一行
# df.iterrows()生成一个可迭代对象，将DataFrame行作为（索引，行数据）组成的Series数据对进行迭代。
# 在for语句中需要两个变量来承接数据：一个为索引变量，即使索引在迭代中不会使用（这种情况可用useless作为变量名）；另一个为数据变量，
# 读取具体列时，可以使用字典的方法和对象属性的方法
for index, row in df.iterrows():
    print(index, row, type(row))  # 每一行都是一个Series
    print(index, row['team'], row['Q1'])


print("-"*50)


# 2.itertuples()
# df.itertuples()生成一个namedtuples类型数据，name默认名为Pandas，可以在参数中指定。

print("-"*50)
# 不包含索引数据
for row in df.itertuples(index=False):
    print(row,type(row))
print("-"*50)
# Pandas(name='Liver', team='E', Q1=89, Q2=21, Q3=24, Q4=64)
# 自定义name
for row in df.itertuples(index=False, name='Gairuo'): # namedtuples
    print(row)
# Gairuo(name='Liver', team='E', Q1=89, Q2=21, Q3=24, Q4=64)

# 使用数据
for row in df.itertuples():
    print(row.Index, row.name)
'''
0 Liver
1 Arry
2 Ack
3 Eorge
4 Oah
5 Harlie
6 Acob
...
'''
# 3.df.items()df.items()和df.iteritems()功能相同，它迭代时返回一个（列名，本列的Series结构数据），实现对列的迭代：
# Series取前三个
for label, ser in df.items():
    print(label)
    print(ser, end='\n\n')
'''
name
0    Liver
1     Arry
2      Ack
3    Eorge
4      Oah
Name: name, dtype: object

team
0    E
1    C
2    A
3    C
4    D
Name: team, dtype: object

Q1
0    89
1    36
2    57
3    93
4    65
Name: Q1, dtype: int64

Q2
0    21
1    37
2    60
3    96
4    49
Name: Q2, dtype: int64

Q3
0    24
1    37
2    18
3    71
4    61
Name: Q3, dtype: int64

Q4
0    64
1    57
2    84
3    78
4    86
Name: Q4, dtype: int64

'''
# 使用iteritems方法遍历DataFrame的每一列
for column, values in df.iteritems():
    print(f"Column: {column}")
    for value in values:
        print(value)

# 同时迭代多列
# 迭代索引和指定的多列，使用Python内置的zip函数将其打包为可迭代的zip对象：
# 迭代索引和指定的两列
for i,n,q in zip(df.index, df.name, df.Q1):
    print(i, n, q)
'''
0 Liver 89
1 Arry 36
2 Ack 57
3 Eorge 93
4 Oah 65
5 Harlie 24
6 Acob 61
7 Lfie 9
8 Reddie 64
...
'''

# 2. 使用apply方法：
# 创建一个DataFrame
data = {'A': [1, 2, 3], 'B': [4, 5, 6]}
df = pd.DataFrame(data)

# 使用apply方法对每一列进行操作
df = df.apply(lambda x: x * 2)
print(df)