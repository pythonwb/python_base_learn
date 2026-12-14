"""
简单来说，生成虚拟变量的方法pd.get_dummies()是将一列或多列的去重值作为新表的列，
每列的值由0和1组成：如果原来位置的值与列名相同，则在新表中该位置的值为1，否则为0。
这样就形成了一个由0和1组成的特征矩阵
# 基本语法
pd.get_dummies(data, prefix=None,
               prefix_sep='_', dummy_na=False,
               columns=None, sparse=False,
               drop_first=False, dtype=None)
其中主要的参数如下。
data：被操作的数据，DataFrame或者Series。
prefix：新列的前缀。
prefix_sep：新列前缀的连接符

"""

import pandas as pd

# 原数据
df = pd.DataFrame({'a': list('adcb'),
                   'b': list('fehg'),
                   'a1': range(4),
                   'b1': range(4,8)})

df
'''
   a  b  a1  b1
0  a  f   0   4
1  d  e   1   5
2  c  h   2   6
3  b  g   3   7
'''

# 生成虚拟变量
result = pd.get_dummies(df.a)
'''
   a  b  c  d
0  1  0  0  0
1  0  0  0  1
2  0  0  1  0
3  0  1  0  0
'''
# 上面看不是很明显我们将转化的列与结果进行融合
df = pd.concat([df[['a']], result], axis=1)
#    a      a      b      c      d
# 0  a   True  False  False  False
# 1  d  False  False  False   True
# 2  c  False  False   True  False
# 3  b  False   True  False  False
print( df)
# 可以看到如果原来位置的值与列名相同，则在新表中该位置的值为1(TRUE)，否则为0(False)。这样就形成了一个由0和1组成的特征矩阵。

# 再看一个案例,并指定新列的前缀
# 创建一个包含分类特征的DataFrame
data = {'City': ['New York', 'Los Angeles', 'Chicago', 'San Francisco']}
df = pd.DataFrame(data)
print(df)
# 使用pd.get_dummies()创建虚拟变量
dummies = pd.get_dummies(df['City'],prefix='City', prefix_sep='_')

# 将虚拟变量与原始DataFrame合并
df = pd.concat([df, dummies], axis=1)

# 打印结果
print(df)
'''
            City  City_Chicago  ...  City_New York  City_San Francisco
0       New York         False  ...           True               False
1    Los Angeles         False  ...          False               False
2        Chicago          True  ...          False               False
3  San Francisco         False  ...          False                True
'''


