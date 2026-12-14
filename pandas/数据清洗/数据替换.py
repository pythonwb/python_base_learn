'''
Pandas中数据替换的方法包含数值、文本、缺失值等替换，经常用于数据清洗与整理、枚举转换、数据修正等情形。
Series和DataFrame中的replace()都提供了一种高效而灵活的方法。
'''
# 指定值替换
# 以下是在Series中将0替换为5：
import pandas as pd
import numpy as np

ser = pd.Series([0., 1., 2., 3., 4.])
ser_replace = ser.replace(0, 5)
print(ser_replace)

# 批量进行替换
ser = pd.Series(['悦颜防晒霜', '清爽防晒', '北湖防晒', '水缸防晒'])
print(ser)
# 按照对应位置一一替换
ser_re_2 = ser.replace(['悦颜防晒霜', '清爽防晒', '北湖防晒', '水缸防晒'],
                       ['悦颜防晒', '沁爽防晒', '蓓护防晒', '水感防晒'])
print(ser_re_2)
# 使用字典映射进行对应替换
ser_re_3 = ser.replace({'清爽防晒': '沁爽防晒', '水缸防晒': '火感防晒'})
print(ser_re_3)
df = pd.DataFrame(
    {'商品名称': ['悦颜防晒霜', '清爽防晒', '北湖防晒', '水缸防晒', '清透防晒'], '售价': [9999, 33, 55, 77, 998]})
'''
商品名称    售价
0  悦颜防晒霜  9999
1   清爽防晒    33
2   北湖防晒    55
3   水缸防晒    77
4   清透防晒   998
'''
print(df)
# 将 商品名称列的'水缸防晒 '替换为'水感防晒',将售价列的999价格改为99
# 嵌套两层字典
df_replace = df.replace({'商品名称': {'水缸防晒': '水感防晒'}, '售价': {9999: 99}})
print(df_replace)
# 修改 指定列的指定数据
df_replace = df.replace({'商品名称': {'水缸防晒': '水感防晒', '清爽防晒': '沁爽防晒'}})
print(df_replace)

# 字符替换
# 替换方法默认没有开启正则匹配模式，直接按原字符匹配替换，如果遇到字符规则比较复杂的内容，可使用正则表达式进行匹配
df = pd.read_excel('../team.xlsx')  # 相对路径获取数据,../表示为当前.py文件所在的上一层文件夹
print(df)

# 将 Liver 改为 Wzry

df.replace(to_replace='Liver', value='Wzry', inplace=True)
print(df)

#  也可以使用正则表达式进行匹配,将以A开头的替换为 New
df_regex_replace = df.replace(to_replace=r'^A.+', value='New', regex=True)  # 记住一定要添加参数 regex = True

# 如果多列规则不一,可以按照字典的形式传入需要替换的规则和对象

# # 将 name 列 A开头的替换为new,将Q1列大于80的替换为888
# df['Q1']= df['Q1'].apply(lambda x:x if x<80 else 888)
# print(df)
print(type(df[df['Q1'] > 80].values))
df_regex_replace_2 = df.replace(to_replace={'name': r'^A.+', 'Q1': df[df['Q1'] > 80].values},
                                value={'name': 'New', 'Q1': 888}, regex=True)
# 或者
# df_regex_replace_2 = df.replace({'name': r'^A.+', 'Q1': df[df.Q1 > 80].Q1.tolist()}, {'name': 'new', 'Q1': 888},  regex=True)
print(df_regex_replace_2)

# 将满足多个规则(或的关系)的都替换为一个值
df_replace = df.replace(regex=[r'^A.+', 'Ben'], value='6B')
print(df_replace)

# 将多个正则用于不同的替换结果
# 例如将name 列的以A开头的name都替换为'AAA',将名字为Ben 替换为大笨妞

df_replace = df.replace(regex={r'^A.+': 'AAA', 'Ben': '大笨妞'})
print(df_replace)

# 缺失值替换

'''
替换可以处理缺失值相关的问题，例如我们可以先将无效的值替换为nan，再进行缺失值处理：
'''

d = {'a': list(range(4)),
     'b': list('ab..'),
     'c': ['a', 'b', np.nan, 'd']
     }
df = pd.DataFrame(d)
# 将.替换为NaN
df.replace('.', np.nan)
# 使用正则表达式，将空格等替换为NaN
df.replace(r'\s*\.\s*', np.nan, regex=True)
# 对应替换，a换b，点换NaN
df.replace(['a', '.'], ['b', np.nan])
# 点换dot，a换astuff
df.replace([r'\.', r'(a)'], ['dot', r'\1stuff'], regex=True)
# b中的点要替换，将b替换为NaN，可以多列
df.replace({'b': '.'}, {'b': np.nan})
# 使用正则表达式
df.replace({'b': r'\s*\.\s*'}, {'b': np.nan}, regex=True)
# b列的b值换为空
df.replace({'b': {'b': r''}}, regex=True)
# b列的点、空格等替换为NaN
df.replace(regex={'b': {r'\s*\.\s*': np.nan}})
# 在b列的点后加ty，即.ty
df.replace({'b': r'\s*(\.)\s*'},
           {'b': r'\1ty'},
           regex=True)
# 多个正则规则
df.replace([r'\s*\.\s*', r'a|b'], np.nan, regex=True)
# 用参数名传参
df.replace(regex=[r'\s*\.\s*', r'a|b'], value=np.nan)

# 在正则表达式中，`\1` 表示对正则表达式中第一个圆括号捕获的内容的引用。在替换的过程中，`\1` 会被匹配的内容替换，这样可以在替换时保留部分原始内容。
#
# 在你的例子中：

'''
df.replace([r'\.', r'(a)'], ['dot', r'\1stuff'], regex=True)
```

这里使用了两个正则表达式。第一个是 `r'\.'`，匹配点（`.`），将其替换为字符串 `'dot'`。
第二个是 `r'(a)'`，通过圆括号捕获了字符 'a'，然后在替换时使用 `\1` 来引用捕获的内容，将其替换为 `'astuff'`。所以，如果某一列中有 'a'，它会被替换为 'astuff'。

这是正则表达式中的一种捕获和引用的机制，允许在替换的过程中引用之前匹配的内容。
'''

'''
对于数据中存在的极端值，过大或者过小，可以使用df.clip(lower, upper)来修剪。
当数据大于upper时使用upper的值，小于lower时用lower的值，这和numpy.clip方法一样
'''
# 包含极端值的数据
df = pd.DataFrame({'a': [-1, 2, 5], 'b': [6, 1, -3]})
df
'''
   a  b
0 -1  6
1  2  1
2  5 -3
'''

# 修剪成最大为3，最小为0
df_clip = df.clip(0, 3)
print(df_clip)
'''
   a  b
0  0  3
1  2  1
2  3  0
'''

# 按列指定下限和上限阈值进行修剪，如下例中数据按同索引位的c值和c对应值+1进行修剪
c = pd.Series([-1, 1, 3])
df.clip(c, c + 1, axis=0)
'''
   a  b
0 -1  0
1  2  1
2  4  3

'''
# note 多个条件的替换

df = pd.DataFrame({
    '门店名称': ['北京店', '上海店'],
    '招商大类': ['方便面', '饮料'],
    '品牌名称': ['白象', '白象']
})
print(df)

# 将上海门店下面的招商大类为饮料的替换为方便面
df.loc[(df.门店名称 == '上海店') & (df.招商大类 == '饮料'), '招商大类'] = '方便面'
print(df)
