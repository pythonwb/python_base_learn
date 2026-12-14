import pandas as pd

# 重复值识别
# df.duplicated()是Pandas用来检测重复值的方法，语法为：
#  检测重复值语法
# df.duplicated(subset=None, keep='first')
'''
它可以返回表示重复行的布尔值序列，默认为一行的所有内容，subset可以指定列。
keep参数用来确定要标记的重复值，可选的值有：
    first：将除第一次出现的重复值标记为True，默认。
    last：将除最后一次出现的重复值标记为True。
    False：将所有重复值标记为True。
    接下来，我们看一些操作示例：
'''
# 原数据
df = pd.DataFrame({
    'A': ['x', 'x', 'z'],
    'B': ['x', 'x', 'x'],
    'C': [1, 1, 2]
})

df
'''
   A  B  C
0  x  x  1
1  x  x  1
2  z  x  2
'''

# 全行检测，除第一次出现的外，重复的为True
df.duplicated()
'''
0    False
1     True  # 此时第二行与第一行重复表示为 True
2    False
dtype: bool
'''

# 除最后一次出现的外，重复的为True
df.duplicated(keep='last')
print(df.duplicated(keep='last'))
'''
0     True
1    False
2    False
dtype: bool
'''

# 所有重复的都为True
df.duplicated(keep=False)
'''
0     True
1     True
2    False
dtype: bool
'''

# 指定列检测
df.duplicated(subset=['B'], keep=False)
'''
0    True
1    True
2    True
dtype: bool
'''
# 删除重复值
# 删除重复值语法
df.drop_duplicates(subset=None,
                   keep='first',
                   inplace=False,
                   ignore_index=False)
'''
参数说明如下。subset：指定的标签或标签序列，仅删除这些列重复值，默认情况为所有列。
            keep：确定要保留的重复值，有以下可选项。
                first：保留第一次出现的重复值，默认。
                last：保留最后一次出现的重复值。
                False：删除所有重复值。
            inplace：是否生效。
            ignore_index：如果为True，则重新分配自然索引（0，1，…，n–1）。
'''
print(df)
#  删除重复行
result = df.drop_duplicates()
# print(result)
'''
   A  B  C
0  x  x  1
2  z  x  2

'''
# 删除指定列的重复值
# 删除A列的重复值
result = df.drop_duplicates(subset=['A'])
'''
   A  B  C
0  x  x  1
2  z  x  2
'''
print(result)
# 保留最后一个
result = df.drop_duplicates(subset=['A'], keep='last')
print(result)
'''
   A  B  C
1  x  x  1
2  z  x  2
'''

# 删除数据
# df.drop()通过指定标签名称和相应的轴，或直接给定索引或列名称来删除行或列。使用多层索引时，可以通过指定级别来删除不同级别上的标签。
'''
# 语法
df.drop(labels=None, axis=0,
        index=None, columns=None,
        level=None, inplace=False,
        errors='raise')
'''
'''
其中的参数说明如下。
labels：要删除的列或者行，如果要删除多个，传入列表。
axis：轴的方向，0为行，1为列，默认为0。
index：指定的一行或多行。
column：指定的一列或多列。
level：索引层级，将删除此层级。
inplace：布尔值，是否生效。
errors：ignore或者raise，默认为raise，如果为ignore，则容忍错误，仅删除现有标签。
'''
df
'''
   A  B  C
0  x  x  1
1  x  x  1
2  z  x  2
'''

# 删除指定行
df.drop([0, 1])
'''
   A  B  C
2  z  x  2
'''

# 删除指定列
df.drop(['B', 'C'], axis=1)
df.drop(columns=['B', 'C'])  # 同上
'''
   A
0  x
1  x
2  z
'''
df2 = df.drop('A', axis=1)
print(df2)

#%%
