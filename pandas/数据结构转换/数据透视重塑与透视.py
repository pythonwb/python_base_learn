"""
要实现基础的透视操作，可以使用df.pivot()返回按给定的索引、列值重新组织整理后的DataFrame。df.pivot()有3个参数
这些参数传入的值是原数据的列名，作用分别如下。index：作为新DataFrame的索引，取分组去重的值；如果不传入，则取现有索引。
columns：作为新DataFrame的列，取去重的值，当列和索引的组合有多个值时会报错，需要使用pd.pivot_table()进行操作。
values：作为新DataFrame的值，如果指定多个，会形成多层索引；如果不指定，会默认为所有剩余的列
"""

import pandas as pd
import numpy as np

df = pd.read_excel('每日库存监控.xlsx')
print(df)
# 查询不同属性,不同的产品的库存数量
pviot_df = df.pivot(index='货品名称',columns='产品属性',values=['最新库存'])
pviot_df2 = df.pivot(index='货品名称',columns='产品属性',values=['最新库存','预计可用天数']) # 指定2个值时会出现多层索引
pviot_df3 = df.pivot(index='货品名称',columns='产品属性') # 不指定透视的值
print(pviot_df)
print(pviot_df2)

# 聚合透视
# 上述的透视只能看到去重交叉的结果,并不能做聚合运算,所以实际工作中我们应该使用pd.pivot_table(),它可以实现类似Excel那样的高级数据透视功能
"""
pd.pivot_table()有以下几个关键参数。
data：要透视的DataFrame对象。
index：在数据透视表索引上进行分组的列。可以传入多个列
values：要聚合的一列或多列。
columns：在数据透视表列上进行分组的列。
aggfunc：用于聚合的函数，默认是平均数mean。
fill_value：透视会以空值填充值。
margins：是否增加汇总行列
margins_name:总计的重新命名
"""

# 查询不同属性,最新库存数量合计,默认为平均值
pivot_table = pd.pivot_table(df,index='产品属性',values='最新库存')
# 产品属性
# 中样    25585.739130
# 小样    35370.703704
# 护肤品   20532.217391
# 正装组合    255.846154
# 耗材     2129.500000
# 赠品     4677.020000


# 查询不同属性,最新库存数量合计和平均值

pivot_table2 = pd.pivot_table(df,index='产品属性',values=['最新库存'],aggfunc=['sum','mean']) # 值与计算方法会形成二级索引的结构
#          sum          mean
#         最新库存          最新库存
# 产品属性
# 中样    588472  25585.739130
# 小样    955009  35370.703704
# 护肤品   944482  20532.217391
# 正装组合    3326    255.846154
# 耗材      8518   2129.500000
# 赠品    233851   4677.020000

# 查询不同属性,不同类型产品的数量
pivot_table3 = pd.pivot_table(df,index='产品属性',columns='划分类型',values='最新库存').T
# note 查询不同属性,不同类型产品的数量,并添加行和列的总计,并修改总计名称为'总的数量'
pivot_table3 = pd.pivot_table(df,index='划分类型',columns='产品属性',values='最新库存',margins=True,margins_name='总的数量') #与上面结果一致,并增加行列总计
# 产品属性            中样            小样  ...           赠品          总的数量
# 划分类型                              ...
# A1    39449.250000  79565.000000  ...          NaN  48478.733333
# A2             NaN  27580.000000  ...          NaN  26991.923077
# B     35380.166667  12908.000000  ...          NaN  33181.307692
# C              NaN  24492.000000  ...          NaN  15164.000000
# D1    14892.500000           NaN  ...          NaN  12403.555556
# D2      771.000000           NaN  ...  4975.042553   4121.322034
# D3             NaN           NaN  ...          NaN    813.250000
# D4             NaN           NaN  ...          NaN     15.500000
# E1       64.000000    321.800000  ...     2.000000    800.000000
# E2             NaN     36.000000  ...    11.000000     19.333333
# 总的数量  25585.739130  35370.703704  ...  4677.020000  16770.907975


# 为不同的列采用不同的计算方法
pivot_table4 = pd.pivot_table(df,index='划分类型',values=['最新库存','预计可用天数'],aggfunc={'最新库存':np.mean,'预计可用天数':np.sum})
print(pivot_table4)

# 创建示例数据
data = {
    'A': ['foo', 'foo', 'foo', 'bar', 'bar', 'bar'],
    'B': ['one', 'one', 'two', 'two', 'one', 'one'],
    'C': [1, 2, 3, 4, 5, 6],
    'D': [10, 20, 30, 40, 50, 60]
}
df = pd.DataFrame(data)

# 定义一个自定义的聚合函数
def custom_agg_func(x):
    return x.max() - x.min()

# 使用pd.pivot_table()进行透视表操作，并传入自定义函数作为aggfunc
pivot_result = pd.pivot_table(df, values='D', index=['A', 'B'], aggfunc=custom_agg_func)

print(pivot_result)

#数据的堆叠和解堆
# 示例
df = pd.DataFrame({
    'A':['a1', 'a1', 'a2', 'a2'],
    'B':['b1', 'b2', 'b1', 'b2'],
    'C':[1, 2, 3, 4],
    'D':[5, 6, 7, 8],
    'E':[5, 6, 7, 8]
})
#     A   B  C  D  E
# 0  a1  b1  1  5  5
# 1  a1  b2  2  6  6
# 2  a2  b1  3  7  7
# 3  a2  b2  4  8  8
print(df)


# 数据的堆叠(stack)和逆透视,解堆(unstack)与透视,非常的相似
# note 首先让我们看看数据的逆透视
# `df.melt()`是Pandas中的一个函数，用于将DataFrame从宽格式（wide format）转换为长格式（long format）。在宽格式中，每一列代表一种变量，而在长格式中，每一行代表一个观察值。`melt()`函数的作用就是将DataFrame中的多个列“融化”为两列：一列包含原始DataFrame中的所有列标签，另一列包含对应的值。
#
# 下面是`df.melt()`函数的语法和参数说明：
# ```python
# df.melt(id_vars=None, value_vars=None, var_name='variable', value_name='value', col_level=None)
# ```
#
# - `id_vars`：指定要保留的列，不被融化的列。如果不指定，则所有列都会被融化。
# - `value_vars`：指定要被融化的列。如果不指定，则除`id_vars`外的所有列都会被融化。
# - `var_name`：指定新生成的列名，用于存储原始DataFrame中列标签的列名，默认为'variable'。
# - `value_name`：指定新生成的列名，用于存储原始DataFrame中值的列名，默认为'value'。
# - `col_level`：如果DataFrame具有多级列索引（MultiIndex），可以指定要融化的列级别。
#
# 下面是一个简单的示例来演示`df.melt()`的用法：
# ```python
# import pandas as pd

# 创建一个示例DataFrame
data = {
    'ID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Math': [85, 90, 88],
    'Science': [78, 85, 80]
}
df = pd.DataFrame(data)

# 使用melt()函数将DataFrame从宽格式转换为长格式
melted_df = df.melt(id_vars=['ID', 'Name'], value_vars=['Math', 'Science'], var_name='Subject', value_name='Score')

print("Original DataFrame:")
print(df)

print("\nMelted DataFrame:")
print(melted_df)

#
# 在上面的示例中，我们首先创建了一个简单的DataFrame `df`，然后使用`melt()`函数将`Math`和`Science`列融化为两列`Subject`和`Score`，并保留`ID`和`Name`列。通过打印原始DataFrame和融化后的DataFrame，你可以看到`melt()`函数的效果。
#
# 希望这个解释对你有帮助。如果还有其他问题或疑问，请随时告诉我。

df_melt = df.melt(id_vars=['A','B'],var_name='逆透视的列',value_name='值',value_vars=['C','D','E'])

print(df_melt)
"""     A   B 逆透视的列  值
0   a1  b1     C  1
1   a1  b2     C  2
2   a2  b1     C  3
3   a2  b2     C  4
4   a1  b1     D  5
5   a1  b2     D  6
6   a2  b1     D  7
7   a2  b2     D  8
8   a1  b1     E  5
9   a1  b2     E  6
10  a2  b1     E  7
11  a2  b2     E  8
"""

df_stack = df.stack()
print(df_stack)
"""
0  A    a1
   B    b1
   C     1
   D     5
   E     5
1  A    a1
   B    b2
   C     2
   D     6
   E     6
2  A    a2
   B    b1
   C     3
   D     7
   E     7
3  A    a2
   B    b2
   C     4
   D     8
   E     8
dtype: object
df_stack的数据类型是<class 'pandas.core.series.Series'>,索引是MultiIndex([(0, 'A'),
"""
# 设置多层索引
df.set_index(['A', 'B'], inplace=True)
'''
       C  D  E
A  B
a1 b1  1  5  5
   b2  2  6  6
a2 b1  3  7  7
   b2  4  8  8
'''
df_stack2 = df.stack()
print(df_stack2)
"""
A   B    
a1  b1  C    1
        D    5
        E    5
    b2  C    2
        D    6
        E    6
a2  b1  C    3
        D    7
        E    7
    b2  C    4
        D    8
        E    8
dtype: int64
"""
# 可以看到堆叠后的数据类型变成了一列Series,所有的列都透视在了多层索引的新增列中。

print(f"df_stack的数据类型是{type(df_stack)},索引是{df_stack.index}")
# 解堆操作df.unstack(),就是进行复原
df_unstack = df_stack2.unstack()
print(df_unstack)
# 解堆后生成的是一个DataFrame。

