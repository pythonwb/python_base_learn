import pandas as pd
import numpy as np


# Series 的分组方法
'''
Series.groupby(
by=None,axis=0, level=None,
as_index=True, 
sort=True, group_keys=True, observed=_NoDefault.no_default, dropna=True)


by 参数:
用于确定 groupby 的组。如果 by 是一个函数，则在对象索引的每个值上调用它。
如果传递了 dict 或 Series，则 Series 或 dict VALUES 将用于确定组（首先对齐 Series 的值;请参阅 .align() 方法）。
如果传递了长度等于所选轴的 list 或 ndarray（请参阅 groupby 用户指南），则按原样使用这些值来确定组。标签或标签列表可以按 中的列进行分组 self 。请注意，元组被解释为（单个）键
'''

ser = pd.Series([390., 350., 30., 20.],
 index=['Falcon', 'Falcon', 'Parrot', 'Parrot'],   name="Max Speed")
'''
ser
Falcon    390.0
Falcon    350.0
Parrot     30.0
Parrot     20.0
Name: Max Speed, dtype: float64
'''

ser.groupby(["a", "b", "a", "b"]).mean()
'''
a    210.0
b    185.0
Name: Max Speed, dtype: float64
'''

ser.groupby(level=0).mean()
'''
Falcon    370.0
Parrot     25.0
Name: Max Speed, dtype: float64
'''

ser.groupby(ser > 100).mean()
'''
Max Speed
False     25.0
True     370.0
Name: Max Speed, dtype: float64
'''

















"""
df.groupby(self, by=None, axis=0, level=None,
           as_index: bool=True, 是否将分组字段设置为索引,默认为True
           sort: bool=True,
           group_keys: bool=True,
           squeeze: bool=False,
           observed: bool=False, dropna=True)
"""
"""

1. **by**: 这是 `groupby()` 函数的主要参数，用于指定按照哪些列进行分组。
可以传入一个列名的字符串，表示按照单个列进行分组，或者传入一个包含多个列名的列表，表示按照多个列进行分组。

2. **axis**: 这个参数用于指定分组的方向，即按行还是按列进行分组。默认值是 `axis=0`，表示按行进行分组。如果要按列进行分组，可以设置 `axis=1`。

3. **level**: 当数据具有多层索引时，可以使用 `level` 参数指定按照哪个索引级别进行分组。

4. **as_index**: 这个参数用于控制分组后的索引设置。
默认值是 `as_index=True`，表示分组列将作为索引。如果设置为 `as_index=False`，则分组列不会作为索引，而会保留为普通列。

5. **sort**: 这个参数用于指定分组后的结果是否按照分组键进行排序。默认值是 `sort=True`，表示进行排序。如果设置为 `sort=False`，则不进行排序。

6. **group_keys**: 当使用多列进行分组时，`group_keys` 参数控制是否为每个分组添加分组键作为索引。
默认值是 `group_keys=True`，表示添加分组键。如果设置为 `group_keys=False`，则不添加分组键。

这些参数可以根据具体的数据和分析需求进行灵活的配置，以实现准确和高效的数据分组操作。
"""
# DaraFrame 分组

df = pd.read_excel('./team.xlsx')

print(df)

# 对team 进行分组,然后对各分组进行求和
print(df.groupby(by='team').sum())

# note 对不同的列使用不同的聚合方式,采用.agg的方法,最后形成一个DataFrame对象
grouped = df.groupby(by='team').agg({'Q1': 'sum',  # 求和
                                     'Q2': 'mean',  # 求均值
                                     'Q3': 'max',  # 求最大值
                                     'Q4': 'count'  # 计数
                                     })
print(grouped)
print(type(grouped))

# note 还可以对同一列应用不同的聚合方法

grouped2 = df.groupby(by='team').agg({'Q1': ['sum', 'count']})
print(grouped2)
# note 还可以对不同的列,应用不同的聚合方法
grouped3 = df.groupby(by='team').agg({'Q1': ['sum', 'count'],
                                      'Q2': ['max', 'min']})
print(grouped3)

# Series 应用分组
print(df.Q1.groupby(df.team).sum())  # 此处注意的是groupby里面必须写df.team,不能直接写'team',只有这样才能形成对df.Q1这个Series的索引映射
print("-" * 80)
# 按照标签进行分组
# grouped = df.groupby('col') 按照单列进行分组
# # grouped = df.groupby(['col1,col2']) 按照多列进行分组
# grouped = df.groupby('team',axis=1) 按照行进行分组聚合
grouped1 = df.groupby('team', axis=0).sum()
print(grouped)
print("-" * 80)
print(grouped1)
print("-" * 80)

# note :分组对象
# note 该 groups 属性是一个字典，其键是计算出的唯一组，相应的值是属于每个组的轴标签。在上面的例子中，我们有
#  Groupby 对象

df = pd.DataFrame(
    {
        "A": ["foo", "bar", "foo", "bar", "foo", "bar", "foo", "foo"],
        "B": ["one", "one", "two", "three", "two", "two", "one", "three"],
        "C": np.random.randn(8),
        "D": np.random.randn(8),
    }
)

#      A      B         C         D
# 0  foo    one  0.469112 -0.861849
# 1  bar    one -0.282863 -2.104569
# 2  foo    two -1.509059 -0.494929
# 3  bar  three -1.135632  1.071804
# 4  foo    two  1.212112  0.721555
# 5  bar    two -0.173215 -0.706771
# 6  foo    one  0.119209 -1.039575
# 7  foo  three -1.044236  0.271860
# df.groupby(["A"]) 的语法糖形式的写法如下
grouped = df.groupby("A")




df.groupby("A").groups
# {'bar': [1, 3, 5], 'foo': [0, 2, 4, 6, 7]}


# 能够注意到,最终具体做分组操作时,所调用的方法都来自于 pandas 中的 groupby 对象,这个对象上定义了许多方法,也具有一些方便的属性。
gb = df.groupby('team', axis=0)
# 通过 ngroups 属性,可以访问分为了多少组:
gb.ngroups
# 通过 groups 属性,可以返回从 组名映射到 组索引列表的字典:
gb.groups


# 通过 get_group 方法可以直接获取所在组对应的行,此时必须知道组的具体名字:

# 当 size 作为 DataFrame 的属性时,返回的是表长乘以表宽的大小,但在 groupby 对象上表示统计每个组的
# 元素个数:

# apply 的使用
# 在设计上,apply 的自定义函数传入参数与 filter 完全一致,只不过后者只允许返回布尔值。现如下解决上述 计算问题:
def BMI(x):
    Height = x['Height'] / 100

    Weight = x['Weight']

    BMI_value = Weight / Height ** 2

    return BMI_value.mean()


gb.apply(BMI)

df = pd.DataFrame({'A': ['foo', 'bar', 'foo', 'bar',
                         'foo', 'bar', 'foo', 'foo'],
                   'B': ['one', 'one', 'two', 'three',
                         'two', 'two', 'one', 'three'],
                   'C': np.random.randn(8),
                   'D': np.random.randn(8)})
grouped = df.groupby('A')
for name, group in grouped:
    print(name)
    print(group)

#
# 选择组(get_group()函数)
# 可以使用get_group()
# 函数得到某个组
grouped.get_group('bar')  # 传入的参数必须来自分组的列

# 表达式
# 本质上是生成布尔数据的序列进行分组

# 按照索引是否为偶数进行分组
grouped = df.groupby(lambda x: x % 2 == 0).sum()
grouped = df.groupby(df.index % 2 == 0).sum()  # 同上

print(grouped)
# 按照索引是否大于50 进行分组
grouped = df.groupby(lambda x: x > 50).sum()
grouped = df.groupby(df.index > 50).sum()  # 同上
print(grouped)
print("-" * 80)
# 按照列名是否包含'Q'进行分组(分成两列)
grouped = df.groupby(lambda x: "Q" in x, axis=1).sum()
print(grouped)

# # 使用筛选 条件函数对数据进行分组
df.groupby(df.index % 2 == 0)  # 按照奇偶进行分组
# 按照字母首字母进行分组
df.groupby(df.name.str[0])
# 按照AB和,其他团队进行分组
print("-" * 80)
print(df.groupby(df.team.isin(['A', 'B'])).sum())

# 按照日期和小时进行分组
df.groupby([df.time.date, df.time.hour])

# 类似于我们之前学过的增加新列的方法df.assign()，agg()可以指定新列的名字
# 指定列名，列表是为原列和方法
df.groupby('team').Q1.agg(Mean='mean', Sum='sum')
df.groupby('team')['Q1','Q2'].agg(总分='sum')
df.groupby('team').agg(Mean=('Q1', 'mean'), Sum=('Q2', 'sum'))
df.groupby('team').agg(
    Q1_max=pd.NamedAgg(column='Q1', aggfunc='max'),
    Q2_min=pd.NamedAgg(column='Q2', aggfunc='min')
)