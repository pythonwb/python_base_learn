import numpy as np
import pandas as pd

'''
该 MultiIndex 对象是标准对象的分层类似物，标准 Index 对象通常将轴标签存储在 pandas 对象中。
你可以把它 MultiIndex 看作是一个元组数组，其中每个元组都是唯一的。
A MultiIndex 可以从数组列表 （using ）、元组数组 （using ）、交叉的可迭代对象集 （using ） 或 DataFrame 
 MultiIndex.from_frame()
 MultiIndex.from_arrays() 
 MultiIndex.from_tuples() 
 MultiIndex.from_product() ） 创建。 Index 构造函数在传递元组列表时将尝试返回  MultiIndex 。
 以下示例演示了初始化 MultiIndexes 的不同方法。
'''

# 多层索引的创建

# 1.通过序列创建多层索引

# 定义一个序列
arrays = [[1, 1, 2, 2], ['A', 'B', 'A', 'B']]
# 生成多层索引
index = pd.MultiIndex.from_arrays(arrays, names=('class', 'team'))
index
'''
MultiIndex([(1, 'A'),
            (1, 'B'),
            (2, 'A'),
            (2, 'B')],
           names=['class', 'team'])
'''

# 通过元组 创建
arrays = [
    ["bar", "bar", "baz", "baz", "foo", "foo", "qux", "qux"],
    ["one", "two", "one", "two", "one", "two", "one", "two"],
]

tuples = list(zip(*arrays))

print(tuples)
'''
[('bar', 'one'),
 ('bar', 'two'),
 ('baz', 'one'),
 ('baz', 'two'),
 ('foo', 'one'),
 ('foo', 'two'),
 ('qux', 'one'),
 ('qux', 'two')]
'''

index = pd.MultiIndex.from_tuples(tuples, names=["first", "second"])

print(index)
'''
MultiIndex([('bar', 'one'),
            ('bar', 'two'),
            ('baz', 'one'),
            ('baz', 'two'),
            ('foo', 'one'),
            ('foo', 'two'),
            ('qux', 'one'),
            ('qux', 'two')],
           names=['first', 'second'])
'''

s = pd.Series(np.random.randn(8), index=index)

print(s)
'''

first  second
bar    one       0.469112
       two      -0.282863
baz    one      -1.509059
       two      -1.135632
foo    one       1.212112
       two      -0.173215
qux    one       0.119209
       two      -1.044236
dtype: float64
'''
# 实例2
# 定义一个两层的序列
arrays = [[1, 1, 2, 2], ['A', 'B', 'A', 'B']]
# 转换为元组
tuples = list(zip(*arrays))
tuples
# [(1, 'A'), (1, 'B'), (2, 'A'), (2, 'B')]
# 将元组转换为多层索引对象
index = pd.MultiIndex.from_tuples(tuples, names=['class', 'team'])
# 使用多层索引对象
pd.Series(np.random.randn(4), index=index)
'''
class  team
1      A       1.385282
       B      -0.408095
2      A      -0.229540
       B      -2.558624
dtype: float64
'''

# 当您希望在两个可迭代对象中对元素进行时，使用该 MultiIndex.from_product() 方法可以更容易
# 可迭代对象的笛卡儿积
iterables = [["bar", "baz", "foo", "qux"], ["one", "two"]]

index = pd.MultiIndex.from_product(iterables, names=["first", "second"])
print(index)
'''
MultiIndex([('bar', 'one'),
            ('bar', 'two'),
            ('baz', 'one'),
            ('baz', 'two'),
            ('foo', 'one'),
            ('foo', 'two'),
            ('qux', 'one'),
            ('qux', 'two')],
           names=['first', 'second'])
'''

# 将DataFrame转为多层索引对象


df = pd.DataFrame(
    [["bar", "one"], ["bar", "two"], ["foo", "one"], ["foo", "two"]],
    columns=["first", "second"],
)

pd.MultiIndex.from_frame(df)
'''
MultiIndex([('bar', 'one'),
            ('bar', 'two'),
            ('foo', 'one'),
            ('foo', 'two')],
           names=['first', 'second'])

'''
s= pd.Series(np.random.randn(4),index= pd.MultiIndex.from_frame(df))
print(s)
'''
first  second
bar    one      -1.103201
       two      -1.289948
foo    one       0.767552
       two      -0.935935
dtype: float64

'''







# 通过分组创建多层索引
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\pandas\多层索引\team.xlsx')

print(df)
# print(df.mean())
# print(df.mean(axis=1))
# 按照团队分组,各团队中平均成绩及格的人数
# 由于新版本的原因 在此之前介绍一个新的函数
"""
`select_dtypes()`是Pandas中的一个函数，用于根据数据类型选择DataFrame中的列。它允许你按照指定的数据类型来筛选DataFrame的列，从而方便地选择需要处理的列。
函数签名：
```python
DataFrame.select_dtypes(include=None, exclude=None)
```

参数说明：
- `include`: 可选参数，用于指定包含哪些数据类型的列。它可以是数据类型、数据类型列表或者None。默认为None，
表示不限制数据类型。可以传入单个数据类型（如`int`、`float`、`object`等），或者是数据类型列表（如`[int, float]`）。
- `exclude`: 可选参数，用于指定排除哪些数据类型的列。同样可以传入数据类型、数据类型列表或者None。默认为None，表示不排除任何数据类型。


通过使用`select_dtypes()`函数，我们可以轻松地对DataFrame的列进行分类和筛选，从而更方便地进行数据处理和分析。
"""
df_group = df.groupby(['team', df.select_dtypes(include='int').mean(1) > 60]).count()
print(df_group)
''''
            name  Q1  Q2  Q3  Q4
team                            
A    False    15  15  15  15  15
     True      2   2   2   2   2
B    False    14  14  14  14  14
     True      8   8   8   8   8
C    False    17  17  17  17  17
     True      5   5   5   5   5
D    False    11  11  11  11  11
     True      8   8   8   8   8
E    False    16  16  16  16  16
     True      4   4   4   4   4
'''
df_group2 = df.groupby(['team']).agg('mean', 'max', 'min')
print(f"这是:{df_group2}")

# 创建Series时设置分层索引
l = [['A组', 'A组', 'B组', 'B组'], ['01', '02', '03', '04']]
s = pd.Series(['张三', '李四', '王五', '赵六'], index=l)
'''
A组  01    张三
    02    李四
B组  03    王五
    04    赵六
dtype: object
'''
print(s)
# 设置索引名字
s.index.names = ['分组', '编号']
''''
分组  编号
A组  01    张三
    02    李四
B组  03    王五
    04    赵六
'''
print(s)

# 通过序列创建多层索引
# 多层索引是一个元组对序列,其中每个元组对都是唯一的
# 定义一个序列
arrays = [[1, 1, 2, 2], ['A', 'B', 'A', 'B']]
# 生成多层索引
multi_index = pd.MultiIndex.from_arrays(arrays, names=['class', 'team'])
print(multi_index)
# 用这个索引对象生成df
df = pd.DataFrame({'Q1': 60, 'Q2': 70}, index=multi_index)
print(df)
pd.pivot_table(df)
pd.read_csv()
