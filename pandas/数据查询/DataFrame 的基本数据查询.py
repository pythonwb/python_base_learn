import numpy as np
import pandas as pd

#  pandas 取 行 列的注意对象
df = pd.read_excel('https://www.gairuo.com/file/data/dataset/team.xlsx')
print(df)
print(type(df))

# 切片操作[],我们可以像列表那样利用切片功能选择部分行的数据，但是不支持仅索引一条数据:
# 需要注意的是，切片的逻辑和Python列表的逻辑一样，不包括右边的索引值。
"""
在DataFrame中，可以使用切片功能来选择部分行的数据。例如，使用切片操作 `df[start:end]` 可以选择从 `start` 索引到 `end-1` 索引之间的行数据。

然而，DataFrame不支持像列表那样仅使用索引选择单个行的数据，即无法直接使用 `df[index]` 来选择单行数据。这是因为DataFrame中的索引可以不是唯一的，
可能存在重复的索引值。因此，使用单个索引来选择行数据会引起歧义。

如果要选择单个行的数据，有几种常用的方法：

1. 使用`.loc`或`.iloc`方法：这两个方法可以通过指定行索引标签或整数位置来选择单个行数据。例如，使用 `.loc[index]` 或 `.iloc[index]`
 来选择具有指定索引标签或整数位置的行数据。

2. 使用布尔索引：可以使用布尔条件来选择满足条件的行数据。例如，使用 `df[condition]` 来选择满足条件的行数据。

3. 使用`.head()`或`.tail()`方法：可以使用`.head(n)`选择DataFrame的前n行数据，或使用`.tail(n)`选择DataFrame的后n行数据。

总结起来，虽然DataFrame不支持直接使用单个索引来选择单行数据，
但可以通过其他方法来实现对单行数据的选择，如使用`.loc`、`.iloc`、布尔索引或`.head()`/`.tail()`方法。
"""
# -方括号 写数组,表示取行,对行进行操作
# - 方括号 ,写字符串 表示取列,对列进行操作
print(df[:1])  # 去第一行的数据
print(df[:20])  # 取前20行数据
print(df[2:20:2])  # 去第三行到第20行的数据,步长为2
# 取列的数据
t1 = df[['team']]
t2 = df['team']
print(f"t1的内容是:{t1},类型是{type(t1)}")  # 取team 这一列数据,返回DataFrame  需要区别的是，如果只有一列，则会是一个DataFrame:
print(f"t内容是{t2},类型是{type(t2)}")  # 取team 这一列数据返回Series，注意两者的区分

#  按轴标签loc
"""
df.loc的格式是df.loc[<行表达式>列表达式>],冒号在loc中是闭合的,会取到冒号后面的内容
如果列表达式部分不传将返回全部的列,Series仅支持行表达式进行索引的部分。
loc操作通过索引和列的条件筛进出果仅返回一条数据，则类型为Series
"""

# 取某行某列的数据

# 获取第 5.8,15 行,Q1,Q4两列的数据
print(df.loc[[4, 7, 14], ['Q1', 'Q2']])

print(df.loc[0])  # 获取第一行数据
print(df.loc[[0, 5, 8]])  # 获取指定的行的数据,以列表的形式传入参数
print(df.loc[:, 'Q1':'Q4'])  # 取Q1到Q4列的所有行

# 按照 索引 标签 'iloc'

# 取行的数据
print(df.iloc[1])  # 取第一行的数据
print(df.iloc[[1, 2, 4]])  # 取第2,3,5行的数据
print(df.iloc[0:5])  # 取第1到第5行的数据
print(df.iloc[0:10:2])  # 取第1到第10行的数据,步长为2
print("-" * 60)

#  取列的数据
# 取 第一列的数据
print(df.iloc[:0])  # 取第一列的数据
print("-" * 60)
# 取第2,3,4列的数据
print(df.iloc[:, [1, 3, 4]])
# 取第1到4列的数据,步长为1
print(df.iloc[:, 0:3:1])

# 取某行某列的数据

# 获取第 5.8,15 行,Q1,Q4两列的数据
print(df.iloc[[4,7,14],[2,5]])