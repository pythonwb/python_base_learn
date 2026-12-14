import pandas as pd
import numpy as np

df = pd.DataFrame(np.arange(12).reshape((3, 4)), columns=list('abcd'))
print(df)
#  简单的索引操作
# 获取index：df.index
print(
    f"df的索引:{df.index},数据类型是:{type(df.index)}")  # df的索引:RangeIndex(start=0, stop=3, step=1),数据类型是:<class 'pandas.core.indexes.range.RangeIndex'>

# 指定index ：df.index = ['x','y','z']
# 原来为123,改为xyz
df.index = ['x', 'y', 'z']
print(df)

# NOte : 重新设置index : df.reindex(list("abcedf"))

# Note: 在Series中使用
s = pd.Series([1, 2, 3, 4], name='foo', index=pd.Index(['a', 'b', 'c', 'd'], name='idx'))

# 默认情况下
print(s.reset_index())
print(type(s.reset_index()))  # <class 'pandas.core.frame.DataFrame'>
'''
  idx  foo
0   a    1
1   b    2
2   c    3
3   d    4
'''
# 重置索引后会变成新的df,可以对于原来的值所在的列指定新的列名

print(s.reset_index(name='value'))

'''

  idx  value
0   a      1
1   b      2
2   c      3
3   d      4
'''
# 如果指定drop参数为True 就会删除原来的索引
print(s.reset_index(drop=True))
'''
0    1
1    2
2    3
3    4
'''
#  note 在Dataframe中使用 reset_index
df = pd.DataFrame([('bird', 389.0),
                   ('bird', 24.0),
                   ('mammal', 80.5),
                   ('mammal', np.nan)],
                  index=['falcon', 'parrot', 'lion', 'monkey'],
                  columns=('class', 'max_speed'))
'''
df
         class  max_speed
falcon    bird      389.0
parrot    bird       24.0
lion    mammal       80.5
monkey  mammal        NaN
'''
# note 当我们重置索引时，旧索引被添加为一列，并使用一个新的顺序索引
# >>> df.reset_index()
#     index   class  max_speed
# 0  falcon    bird      389.0
# 1  parrot    bird       24.0
# 2    lion  mammal       80.5
# 3  monkey  mammal        NaN


df = df.reindex(list('xyzeh'))  # note 对于之前不存在的索引会显示为NaN ,类似于将之前索引存在的数据赋值给新的索引位置的值

#  统一修改了列名
df = df.reindex(list('xyzeh'), axis=1)  # axis=1 时便是重新设置列索引,统一修改了列名
df = df.reindex(columns=list('xyzeh'))

print(df)
# reset_index 重置索引将 DataFrame 的索引重置为默认的整数索引（0, 1, 2, ...）。

# df.reset_index()
df.reset_index(names='ces')
print(df)

# 两者的区别
'''
`reindex` 和 `reset_index()` 是 Pandas 中两个不同的方法，它们有不同的作用和用途。

1. **`reindex`：**
   - `reindex` 是用于更改 DataFrame 的行和列的顺序，或者根据新的索引重新排序数据。
   - 通过 `reindex`，你可以传递新的索引或列标签，Pandas 会根据这些新的标签重新排列数据。
   - 通常，`reindex` 还可以用于在数据中插入缺失的值或删除多余的值。
   - 例如：
     ```python
     df.reindex(index=new_index, columns=new_columns)
     ```

2. **`reset_index()`：**
   - `reset_index` 是用于将 DataFrame 的索引重置为默认的整数索引（0, 1, 2, ...）。
   - 当你对 DataFrame 进行一些操作，比如分组、筛选或合并，可能会导致索引变得混乱，`reset_index` 可以重新设置索引，使其变为默认的整数索引。
   - `reset_index` 还可以创建一个新的 DataFrame，原始索引变成一个新的列，而不是删除原始索引。
   - 例如：
     ```python
     df.reset_index()
     ```

总的来说，`reindex` 是用于重新排列索引和列标签的数据，而 `reset_index()` 是用于重新设置索引为默认整数索引，并可能创建一个新的 DataFrame。

'''

df = pd.DataFrame(np.arange(12).reshape((3, 4)), columns=list('abcd'))

# Note: 指定某一列作为index ：df.set_index("Country",drop=False)
df1 = df.set_index('a')
df2 = df.set_index('a', drop=False)  # drop = False 时会保留原有的列,默认为True
print(df1)
print(df2)

# 指定一个Series 作为索引
df3 = df.set_index(pd.Series(range(3)))
print(df3)

# 同时指定索引和现有字段(复合索引)
s = pd.Series(range(3))
df4 = df.set_index([s, 'a'])
print(df4)

df5 = df.set_index(['a', 'b'], drop=False)  # 将a,b两列设置为索引
print(df5)

# 返回index的唯一值：df.set_index("Country").index.unique()
print(df1.index.unique())
print(type(df1.index.unique()))

print('-' * 50)
# 复合索引
a = pd.DataFrame(
    {'a': range(7), 'b': range(7, 0, -1), 'c': ['one', 'one', 'one', 'two', 'two', 'two', 'two'], 'd': list('hijklmn')})
'''
   a  b    c  d
0  0  7  one  h
1  1  6  one  i
2  2  5  one  j
3  3  4  two  k
4  4  3  two  l
5  5  2  two  m
6  6  1  two  n
'''
print(f'这是\n{a}')
# 将cd两列设置为索引然后截取a列
b = a.set_index(['c', 'd'])['a']  # 多层索引,列表中还可以加元素
print(b)
'''
c    d
one  h    0
     i    1
     j    2
two  k    3
     l    4
     m    5
     n    6
Name: a, dtype: int64
'''
print('-' * 50)

print('-' * 50)
# 复合索引的具体位置的值,
print(b['one']['j'])  # 取到one、j 对应的值 为2
print('-' * 50)

d = a.set_index(['d', 'c'])['a']  # 把d放在前面
print(d)
# 取 所有 one  的值
print(f"交换前:{d.index}")
e = d.swaplevel()  # 反转索引的位置
print(e)
print(f"交换后:{e.index}")
print('-' * 50)
one = d.swaplevel()['one']
print(one)
#
f = a.set_index(['c', 'd'])
print(f)
# 取 one j 在发对应的值
print(f.loc[:, ['a', 'b']])  # 先按照DaFrame 的方法取到所有的行
print('-' * 50)
print(f.loc[:, ['a', 'b']].loc['one'])  # 再按照外层行索引,取到所有为one 的数据
print('-' * 50)
print(f.loc[:, ['a', 'b']].loc['one'].loc['j'])  # 最后取所需的 j 数据

# 索引的重命名,df.rename_axis方法
df = pd.read_excel('./team.xlsx')
print(df)

# 默认为修改行索引
data = df.set_index('name')
# 将data的索引改名为student_name,
print(data)
data = data.rename_axis("student_name")
print(data)
# 修改列索引的名字
data2 = df.rename_axis('季度', axis='columns')  # 需要指定修改的参数为列索引
print(f"data2:{data2}")

# 多层索引修改索引名,
print(f"f:{f}")
# 一次性修改,以列表的形式传入
f2 = f.rename_axis(['C', 'D'])  # 将索引名改为大写的
print(f"修改后:{f2}")

# 指定层级和位置修改,以字典的形式传入参数
f3 = f.rename_axis(index={'c': '甲', 'd': '乙'})
print(f"指定修改后的索引为:{f3}")
# 修改多层列名索引
# df.rename_axis(columns={'name':'s_name',b:'傻逼'})
# df.rename_axis(columns = str.upper) # 列索引名变为大写


# 删除原索引
data = data.reset_index()  # level 参数可以指定层级,当有多层索引存在时
print(data)

# 将标题作为第一行
df = pd.DataFrame({'A': ['SDS', 'SDA', 'FSAF'], 'B': ['SF', 'ASD', 'SDA'], 'C': ['SAD', 'ASF', 'ASF']}, index=range(3))
print(df)
df = df.reset_index().T.reset_index(drop=True).T
# df= df.reset_index(drop=True)
df = df.set_index(0)
print(df)

