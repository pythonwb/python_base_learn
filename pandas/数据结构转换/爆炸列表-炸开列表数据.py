# 将一个具有列表特征的数据,拆封到行,炸开为行数据, 本质上是对Series 进行操作
import pandas as pd

# 下面的两行数据中有类似列表的值，我们将它们炸开后，它们排好了队，但是依然使用原来的索引
s = pd.Series([['1', '2', '3'], 'dog', list('abcd'), [], [3, 4]])
print(s)
"""
0         [1, 2, 3]
1               dog
2       [a, b, c, d]
3                []
4            [3, 4]
dtype: object
"""
s_explode = s.explode()
# 0      1
# 0      2
# 0      3
# 1    dog
# 2      a
# 2      b
# 2      c
# 2      d
# 3    NaN
# 4      3
# 4      4
# dtype: object

print(s_explode)

# DataFrame的爆炸

# DataFrame可以对指定列实施爆炸
# 原始数据
df = pd.DataFrame({'A': [[1, 2, 3], 'foo', [], [3, 4]], 'B': range(4)})

'''
           A  B
0  [1, 2, 3]  0
1        foo  1
2         []  2
3     [3, 4]  3
'''

# 爆炸指定列
# 指定爆炸A列数据
df.explode('A')
'''
     A  B
0    1  0
0    2  0
0    3  0
1  foo  1
2  NaN  2
3    3  3
3    4  3
'''

# 对于非列表格式,我们可以先转为列表再进行爆炸
# 原数据
df = pd.DataFrame([{'var1': 'a,b,c', 'var2': 1},
                   {'var1': 'd,e,f', 'var2': 2}])

'''
    var1  var2
0  a,b,c     1
1  d,e,f     2
'''
# c拆分为列表
# df = df.assign(var_split = df.var1.str.split(','))
# print(df)
# print(df.explode('var_split'))
'''
    var1  var2 var_split
0  a,b,c     1         a
0  a,b,c     1         b
0  a,b,c     1         c
1  d,e,f     2         d
1  d,e,f     2         e
1  d,e,f     2         f
'''
#或者一步到位

# 使用指定同名列的方式对列进行修改

print(df.assign(var1 = df.var1.str.split(',')).explode('var1'))
'''
  var1  var2
0    a     1
0    b     1
0    c     1
1    d     2
1    e     2
1    f     2
'''
# 对于同时炸开多列时,要保持列表的长度一致,否则无法炸开
df= pd.DataFrame({'姓名':[['刘备','张飞','关羽'],['曹操']],'坐骑':[['的卢马','宝马','赤兔马','神驹'],['奔驰']]},)
print(df)
print('*'*80)
# 报错:
# explode_df = df.explode(['姓名','坐骑']) # ValueError: columns must have matching element counts
# 列表长度不一致,同时对多列进行分组,遍历每一列的数据,当做一个Series进行炸开
ex_df = df.apply(lambda x:x.explode(x.name))
print(ex_df)