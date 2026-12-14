'''
object和StringDtype是Pandas的两个文本类型。在1.0版本之前，
object是唯一文本类型，Pandas会将混杂各种类型的一列数据归为object，不过在1.0版本之后，
使用官方推荐新的数据类型StringDtype，这样会使代码更加清晰，处理更加高效。
'''

# 默认情况下，文本数据会被推断为object类型：
import pandas as pd
import numpy as np
# 原数据
df = pd.DataFrame({
    'A':['a1', 'a1', 'a2', 'a2'],
    'B':['b1', 'b2', None, 'b2'],
    'C':[1, 2, 3, 4],
    'D':[5, 6, None, 8],
    'E':[5, None, 7, 8]
})

# 查看数据类型
# df.dtypes
print(df.dtypes)

'''
A     object
B     object
C      int64
D    float64
E    float64
dtype: object
'''
# 如果想使用string类型，需要专门指定
# 指定数据类型

# 指定Series的数据类型
s =pd.Series(['a', 'b', 'c'], dtype="string")
print(s.dtypes)
s2 =pd.Series(['a', 'b', 'c'], dtype=pd.StringDtype())
print(s2.dtypes)
'''
0    a
1    b
2    c
dtype: string
'''

# 指定 Dataframe的数据类型
# df = pd.DataFrame({
#     'A':['a1', 'a1', 'a2', 'a2'],
#     'B':['b1', 'b2', None, 'b2'],
#     'C':[1, 2, 3, 4],
#     'D':[5, 6, None, 8],
#     'E':[5, None, 7, 8]
# },dtype='string')
# print(df.dtypes)

# 数据类型转换
print(df.convert_dtypes().dtypes)

print('*'*8)
# 也可以使用astype
s = pd.Series(['a','b','c'])
s2 = pd.Series(['1.1','2.5','3.1415926'])
print(s.dtypes,s2.dtypes) # object object


print('*'*8)
#转为字符串和浮点型
print(s.astype('string').dtypes,s2.astype('float').dtypes) # string float64