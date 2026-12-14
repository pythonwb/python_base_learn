import pandas as pd
import numpy as np



#一般使用特殊类型NaN代表缺失值，
# 可以用NumPy定义为np.NaN或np.nan。
# 在Pandas 1.0以后的版本中，实验性地使用标量pd.NA来代表。



# 原数据
df = pd.DataFrame({
    'A':['a1', 'a1', 'a2', 'a2'],
    'B':['b1', 'b2', None, 'b2'],
    'C':[1, 2, 3, 4],
    'D':[5, 6, None, 8],
    'E':[5, None, 7, 8]
})

df
print(df)
'''
    A     B  C    D    E
0  a1    b1  1  5.0  5.0
1  a1    b2  2  6.0  NaN
2  a2  None  3  NaN  7.0
3  a2    b2  4  8.0  8.0
'''
#以上数据中，2B、2D、1E为缺失值。如果想把正负无穷也当作缺失值，可以通过以下全局配置来设定：
# 将无穷值设置为缺失值
pd.options.mode.use_inf_as_na = True

# 缺失值的判断
#  df.inna() 可以对df中的所有列进行判断，返回一个布尔型DataFrame
# df.nonna() 返回一个布尔型DataFrame，与df.inna()相反
print(df.isna())
print(df.notna())

# 对某个列也可以进行检测：
print(df['B'].isna())

# 缺失值的统计.sum()
# 对每一列进行统计
print(df.isna().sum()) # 对
# print(df.isnull().sum()) 也行

# 对每一行进行统计
print(df.isnull().sum(axis=1))

# 对整个df进行统计
print(df.isnull().sum().sum())  # 连续两次求和

# 缺失值的筛选
# 1.筛选出有缺失值的行
df
'''
    A     B  C    D    E
0  a1    b1  1  5.0  5.0
1  a1    b2  2  6.0  NaN
2  a2  None  3  NaN  7.0
3  a2    b2  4  8.0  8.0
'''
# 有缺失值的行

'''
    A     B  C    D    E
1  a1    b2  2  6.0  NaN
2  a2  None  3  NaN  7.0
'''
print(df[df.isna().any(axis=1)])


# 筛选出有缺失值的列


# print(df.loc[:,df.isna().any(axis =1)])


# print(df.loc[:, df.isna().any()])






# 利用布尔序列进行筛选

#df_na = df[df.isna().any]
# print(df_na)


# 时间数据中的缺失值
# 对于时间数据中的缺失值，Pandas提供了一个NaT来表示，并且NaT和NaN是兼容的：
# 时间数据中的缺失值
pd.Series([pd.Timestamp('20200101'), None, pd.Timestamp('20200103')])
'''
0   2020-01-01
1          NaT
2   2020-01-03
dtype: datetime64[ns]
'''
# 缺失值的填充
# df
# A     B  C    D    E
# 0  a1    b1  1  5.0  5.0
# 1  a1    b2  2  6.0  NaN
# 2  a2  None  3  NaN  7.0
# 3  a2    b2  4  8.0  8.0
# print(df)
df_filna = df.fillna('填充后的值')
'''
    A      B  C      D      E
0  a1     b1  1    5.0    5.0
1  a1     b2  2    6.0  填充后的值
2  a2  填充后的值  3  填充后的值    7.0
3  a2     b2  4    8.0    8.0
'''
'''
# 填充为 0
df.fillna(0)
# 填充为指定字符
df.fillna('missing')
df.fillna('暂无')
df.fillna('待补充')
# 指定字段填充
df.one.fillna('暂无')
# 指定字段填充
df.one.fillna(0, inplace=True)
# 只替换第一个
df.fillna(0, limit=1)
# 将不同列的缺失值替换为不同的值
values = {'A': 0, 'B': 1, 'C': 2, 'D': 3}
df.fillna(value=values)
'''

# 用 0 填充缺失值
df_fillna_0 = df.fillna(0)
# print(df_fillna_0)

# 用相邻的值填充缺失值

# 用前面的值进行填充
df_fill_f = df.fillna(method='ffill')  # 向下填充
df_fill_f = df.fillna(method='ffill',axis=1)  # 向右边填充.axis = 1 表现填充的轴
# print(df_fill_f)
# 同上.用后面的值填充 ,从上到下,从左到右
df_bfill = df.fillna(method='bfill') # 同样的axis 也可以指定轴
# print(df_bfill)
# 与上面同价
s =df.bfill()
print(s)
df_back_fill = df.fillna(method='backfill')
print(df_back_fill)

# 除了取前后的值.还可用取计算的值
df = pd.DataFrame({
    'A':[11,66,33,None],
    'B':[13,24,None,6],
    'C':[1, 2, None, 4],
    'D':[5, 6, None, 8],
    'E':[5, None, 7, 8]
})

print(df)
# 填充列的平均值
df_fill_mean = df.fillna(df.mean())
print(df_fill_mean)
# 对指定列填充平均值
df_fill_mean_2 = df.fillna(df.mean()['B':'C'])
print(df_fill_mean_2)

print(df.where(pd.notna(df),df.mean(),axis='columns'))

# 缺失值替换,使用字典的形式传参,将指定列中的空值进行替换
df_replace = df.replace({'B':{np.nan:'100'}})
print(df_replace)


# 缺失值删除
# 删除所有有缺失值的行
df.dropna()
# 删除所有有缺失值的列
df.dropna(axis='columns')
df.dropna(axis=1)
# 删除所有值都缺失的行
df.dropna(how='all')
# 删除至少有两个缺失值的行
df.dropna(thresh=2)
# 指定判断缺失值的列范围
df.dropna(subset=['name', 'born'])
# 使删除的结果生效
df.dropna(inplace=True)
# 指定列的缺失值删除
df.col.dropna()

# 缺失值相关的计算

# 原数据
df
'''
    A     B  C    D    E
0  a1    b1  1  5.0  5.0
1  a1    b2  2  6.0  NaN
2  a2  None  3  NaN  7.0
3  a2    b2  4  8.0  8.0
'''

# 对所有列求和
df.sum()
'''
A    a1a1a2a2
C          10
D          19
E          20
dtype: object
'''
# 加法会忽略缺失值，或者将其按0处理，再试试累加：
print(df.D.cumsum)

 # cumsum()和cumprod()会忽略NA值，但值会保留在序列中，可以使用skipna=False跳过有缺失值的计算并返回缺失
# df.count()在统计时，缺失值不计数：
# 缺失值不计数
df.count()
'''
A    4
B    3
C    4
D    3
E    3
dtype: int64

'''

# 原数据
df
'''
    A     B  C    D    E
0  a1    b1  1  5.0  5.0
1  a1    b2  2  6.0  NaN
2  a2  None  3  NaN  7.0
3  a2    b2  4  8.0  8.0
'''
# 再看看缺失值在做聚合分组操作时的情况，如果聚合分组的列里有空值，则会自动忽略这些值（当它不存在）
# 聚合时，空值忽略
df.groupby('B').sum()
'''
    C     D    E
B
b1  1   5.0  5.0
b2  6  14.0  8.0
'''

# 如果需要计入有空值的分组，可将dropna=False传给df.groupby()：

# 聚合计入缺失值
df.groupby('B', dropna=False).sum()
'''
     C     D    E
B
b1   1   5.0  5.0
b2   6  14.0  8.0
NaN  3   0.0  7.0
'''


