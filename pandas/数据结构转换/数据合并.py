import pandas as pd
import numpy as np

# 数据合并之 Join
# join合并默认情况下是把行索引相同的数据合并在一起(类似于SQL的左连接,主键在于左边的行索引,PQ中左连接的合并查询)
df1 = pd.DataFrame(np.ones((2, 4)), index=["A", "B"], columns=list('abcd'))
df2 = pd.DataFrame(np.zeros((3, 3)), index=["A", "B", "C"], columns=list('xwy'))
print(df1)
print(df2)
df3 = df1.join(df2)
df4 = df2.join(df1)
print(df3)
print(df4)
# # join 多个 dataframe
df1.join(df2)  # 可以连用对多个数据完成合并拼接：

df1.join(df2)  # 按索引连接
# left.join([right, right2]) # 连接多个表
# 支持的参数 lsuffix/rsuffix 为左右表后缀
# df1.join(other, on=None, how='left', lsuffix='', rsuffix='', sort=False)


# df 也有 merge 方法，用法与 pd.merge 相同
# left.merge(right, how='inner')
# # 按索引连接
# pd.merge(left, right, left_index=True, right_index=True, how='inner')
# # 列和索引连接
# left.join(right, on=key_or_keys)
# result = left.join(right, on=['key1', 'key2'])
# pd.merge(left, right, left_on=key_or_keys, right_index=True, how='left', sort=False)

# 连接方式
# result = left.join(right, how='inner')
#  取消索引按列连接
# pd.merge(left.reset_index(), right.reset_index(),  on=['key'], how='inner').set_index(['key', 'Y'])


# 数据合并之 merge,

"""
可以将两个 DataFrame 或者 Series 进行连接：

pd.merge(left, right, how='inner', on=None, left_on=None, right_on=None,
         left_index=False, right_index=False, sort=True,
         suffixes=('_x', '_y'), copy=True, indicator=False,
         validate=None)
可以实现类似 SQL 的 join 操作，参数为：

how：连接方式，默认为inner，可设为inner/outer/left/right/cross
on：根据某个字段进行连接，必须存在于两个DateFrame中（若未同时存在，则需要分别使用left_on 和 right_on 来设置）
left_on：左连接，以DataFrame1中用作连接键的列
right_on：右连接，以DataFrame2中用作连接键的列
left_index：bool, default False，将DataFrame1行索引用作连接键
right_index：bool, default False，将DataFrame2行索引用作连接键
sort：根据连接键对合并后的数据进行排列，默认为True
suffixes：对两个数据集中出现的重复列，新数据集中加上后缀 _x, _y 进行区别
"""

left = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3', 'K4', 'G5'],
                     'A': ['A0', 'A1', 'A2', 'A3', 'A2', 'A3'],
                     'B': ['B0', 'B1', 'B2', 'B3', 'B4', 'B5']})

right = pd.DataFrame({'key': ['K0', 'K1', 'K2', 'K3', 'H4'],
                      'C': ['C0', 'C1', 'C2', 'C3', 'C4'],
                      'D': ['D0', 'D1', 'D2', 'D3', 'D4']})

print(left)
print(right)
print("-" * 80)
# inner,内连接
inner_table = pd.merge(left, right, on='key')  # 默认为内连接,取交接
print(inner_table)
print("-" * 80)
# outer 外连接,取并集
out_tale = pd.merge(left, right, on='key', how='outer')
print(out_tale)

print("-" * 80)

# 左连接,左边的key全部都有,右边的缺失部分为NAN
left_table = pd.merge(left, right, on='key', how='left')
print(left_table)

# 右连接,右边的key 全部都有,左边缺失的部分为NAN
print("-" * 80)

right_table = pd.merge(left, right, on='key', how='right')
print(right_table)
# 多个连接键
# 有多个连接键，将两个表按多个关键点（交叉点）连接，默认情况下how=“inner”，会得到一两个数据的交集。
left = pd.DataFrame({'key1': ['K0', 'K0', 'K1', 'K2'],
                     'key2': ['K0', 'K1', 'K0', 'K1'],
                     'A': ['A0', 'A1', 'A2', 'A3'],
                     'B': ['B0', 'B1', 'B2', 'B3']})

right = pd.DataFrame({'key1': ['K0', 'K1', 'K1', 'K2'],
                      'key2': ['K0', 'K0', 'K0', 'K0'],
                      'C': ['C0', 'C1', 'C2', 'C3'],
                      'D': ['D0', 'D1', 'D2', 'D3']})

# 主键为两个,其余的连接方法与上述一致,唯一不同的在于要以列表的形式指定连接的主键(当主键名字不统一,或者有两个主键时)
print(pd.merge(left, right, on=['key1', 'key2']))

# 下边是一个有重复连接键的例子,多对多产生笛卡尔积：
print("-" * 80)
left = pd.DataFrame({'A': [1, 2], 'B': [2, 2]})
right = pd.DataFrame({'A': [4, 5, 6], 'B': [2, 2, 2]})
print(left)
print("-" * 80)
print(right)
print("-" * 80)
repeat_table = pd.merge(left, right, on='B', how='outer', suffixes=['_L', '_R'])  # 使用suffixes指定重复的列名在合并之后的后缀
print(repeat_table)
print("-" * 80)
print(pd.merge(left, right, on='B', how='inner'))

# 一对多连接
"""
其他的还有：

如果指定，则检查合并是否为指定的类型：

“one_to_one” 或 “1:1”: 检查合并键在左右数据集中是否唯一
“one_to_many” 或 “1:m”: 检查合并键在左数据集中是否唯一
“many_to_one” 或 “m:1”: 检查合并键在右数据集中是否唯一
“many_to_many” 或 “m:m”: 允许，但不会检查
连接指示 indicator
"""

left = pd.DataFrame({'A': [1, 2], 'B': [1, 2]})
right = pd.DataFrame({'A': [4, 5, 6], 'B': [2, 2, 2]})
print(pd.merge(left, right, on='B', how='left', validate="one_to_many"))
print(pd.merge(left, right, on='B', how='outer', validate="one_to_many"))
# 连接指示 indicator
# 如果设置 indicator 为 True, 则会增加名为 _merge 的一列，显示这列是多何而来，_merge 列有取三个值：
#
# left_only 只在左表中
# right_only 只在右表中
# both 两个表中都有
print(pd.merge(left, right, on='B', how='outer', indicator=True))

# 按照元素进行合并

df1 = pd.DataFrame({'A': [None, 1], 'B': [None, 2]})
'''
     A    B
0  NaN  NaN
1  1.0  2.0
'''

df2 = pd.DataFrame({'A': [3, 3], 'B': [4, 4]})
'''
   A  B
0  3  4
1  3  4
'''

# 合并
print(df1.combine_first(df2))
'''
     A    B
0  3.0  4.0
1  1.0  2.0
'''
# 示例2
df1 = pd.DataFrame({'A': [None, 1], 'B': [2, None]})
'''
     A    B
0  NaN  2.0
1  1.0  NaN
'''

df2 = pd.DataFrame({'A': [3, 3], 'C': [4, 4]}, index=[1, 2])
'''
   A  C
1  3  4
2  3  4
'''

# 合并
print(df1.combine_first(df2))
'''
     A    B    C
0  NaN  2.0  NaN
1  1.0  NaN  4.0
2  3.0  NaN  4.0
'''
# 在上例中，df1中的A中的空值由于没有B中相同位置的值来替换，仍然为空

# df.combine()
df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
'''
   A  B
0  1  3
1  2  4
'''

df2 = pd.DataFrame({'A': [0, 3], 'B': [2, 1]})
'''
   A  B
0  0  2
1  3  1
'''

# 合并，方法为：s1和s2对应位置上哪个值大就返回哪个值
df1.combine(df2, lambda s1, s2: np.where(s1 > s2, s1, s2))
'''
   A  B
0  1  3
1  3  4
'''
# 也可以直接使用NumPy的函数：
# 取最大值，即上例的实现
df1.combine(df2, np.maximum)
# 取对应最小值
df1.combine(df2, np.minimum)
# 取平均值
# df1.combine(df2,np.mean)
# df.update()

df1 = pd.DataFrame({'a': [None, 2], 'b': [5, 6]})
'''
     a  b
0  NaN  5
1  2.0  6
'''

df2 = pd.DataFrame({'a': [0, 2], 'b': [None, 7]})
'''
   a    b
0  0  NaN
1  2  7.0
'''

# 合并，所有空值被对应位置的值替换
df1.update(df2)
df1
'''
     a    b
0  0.0  5.0
1  2.0  7.0
'''
# 空值对应的位置会被另外一个Dataframe的数据进行替代


df1 = pd.DataFrame({'lkey': ['foo', 'bar', 'baz', 'foo'],
                    'value': [1, 2, 3, 5]})
df2 = pd.DataFrame({'rkey': ['foo', 'bar', 'baz', 'foo'],
                    'value': [5, 6, 7, 8]})
'''
  lkey  value
0  foo      1
1  bar      2
2  baz      3
3  foo      5
  rkey  value
0  foo      5
1  bar      6
2  baz      7
3  foo      8
'''
print(df1)
print(df2)
df_cross = pd.merge(df1,df2,how='cross')
'''
 lkey  value_x rkey  value_y
0   foo        1  foo        5
1   foo        1  bar        6
2   foo        1  baz        7
3   foo        1  foo        8
4   bar        2  foo        5
5   bar        2  bar        6
6   bar        2  baz        7
7   bar        2  foo        8
8   baz        3  foo        5
9   baz        3  bar        6
10  baz        3  baz        7
11  baz        3  foo        8
12  foo        5  foo        5
13  foo        5  bar        6
14  foo        5  baz        7
15  foo        5  foo        8
'''
print(df_cross)


import pandas as pd

def students_and_examinations(students: pd.DataFrame, subjects: pd.DataFrame, examinations: pd.DataFrame) -> pd.DataFrame:
    df1 =pd.merge(subjects,students,how='cross')
    # print(df1)
    df2 = examinations.groupby(['student_id','subject_name']).count().reset_index('attended_exams')
    df3 = pd.merge(df1,df2,on = 'student_id',how='left')
    print(df3)
    # result_df = df2.
    # return result_df