import pandas as pd
import numpy as np

# note 文本分隔
'''
对文本分隔后会生成一个列表，我们对列表进行切片操作，可以找到我们想要的内容。
分隔后还可以将分隔内容展开，形成单独的行。
下例以下划线对内容进行了分隔，分隔后每个内容都成为一个列表。
分隔对空值不起作用
'''
s = pd.Series(['天_地_君_亲_师', '金_木_水_火_土', '风_雨_雷_电_光', np.nan], dtype='string')
print(s)

# 使用下划线进行分割(分割后的元素会形成一个列表)
list_s_split = s.str.split('_')
# 0    [天, 地, 君, 亲, 师]
# 1    [金, 木, 水, 火, 土]
# 2    [风, 雨, 雷, 电, 光]
# 3               <NA>
print(list_s_split)
# 对当前的Series进行分割取前2个元素组成新的Seriest

s_new = s.apply(lambda x: x.split('_')[0:2] if pd.notna(x) and type(x) == str else print(f'{type(x)}'))
print(s_new)
sr = '天_地_君_亲_师'
print(type(sr))
# print(sr.split('_')[0:2])

# 在用.str.split()将数据分隔为列表后，如果想让列表共同索引位上的值在同一列，形成一个DataFrame，可以传入expand=True，
# 还可以通过n参数指定分隔索引位来控制形成几列


# 限定分割次数,从左开始,剩余的不进行分割
s2 = s.str.split('_', n=2)
print(s2)

# 字符分隔展开
# note 按照分隔符张开为几列

s_new = s.str.split('_', expand=True)
'''
      0     1     2     3     4
0     天     地     君     亲     师
1     金     木     水     火     土
2     风     雨     雷     电     光
3  <NA>  <NA>  <NA>  <NA>  <NA>
'''
print(s_new)

# rsplit和split一样，只不过它是从右边开始分隔。如果没有n参数，rsplit和split的输出是相同的
s3 = s.str.rsplit('_', expand=True, n=3)
"""
      0     1     2     3
0   天_地     君     亲     师
1   金_木     水     火     土
2   风_雨     雷     电     光
3  <NA>  <NA>  <NA>  <NA>
"""
print(s3)

# 对于比较复杂的规则，分隔符处可以传入正则表达式：
# 数据
s = pd.Series(["你和我及他"])
# 用正则表达式代表分隔位
s.str.split(r"\和|及", expand=True)
'''
   0  1  2
0  你  我  他
'''
s = pd.Series('he33ll0 89 world ')

# 文本切片选择
# .str.slice()将指定的内容切除掉，不过还是推荐使用s.str[]来切片实现
s = pd.Series(["sun", "moon", "star"])
'''
0     sun
1    moon
2    star
dtype: object
'''

# 以下切掉第一个字符
s_slice = s.str.slice(1)
s_slice1 = s.str[1:]
print(s_slice)
print(s_slice1)
# 同上切掉前2个
s_slice2 = s.str.slice(start=2)
print(s_slice)
print(s_slice2)

# 以下是一些其他用法的示例
s.str.slice()  # 不做任何事
# 切除最后一个以前的，留下最后一个
s.str.slice(start=-1)  # s.str[-1]
# 切除第二位以后的
s.str.slice(stop=2)  # s.str[:2]
# 切除步长为2的内容
s.str.slice(step=2)  # s.str[::2]
# 切除从头开始，第4位以后并且步长为3的内容
# 同s.str[0:5:3]
s.str.slice(start=0, stop=5, step=3)

# 文本划分

# .str.partition可以将文本按分隔符号划分为三个部分(以分隔符为界限,保留分隔符存在)，形成一个新的DataFrame或者相关数据类
# 构造数据
s = pd.Series(['how-are-you', 'what-are-you-doing'])
print(s)
# 分为三列
df_s = s.str.partition("-")
print(df_s)

# .str.partition 的其他用法

# 从右边开发划分
s_par_right = s.str.rpartition("-")
print(s_par_right)

# 指定分隔符
s = pd.Series(['how-are-you', 'what-are-you-doing'])
s_df_par = s.str.partition('are')
print(s_df_par)

s = pd.Series(['how are you', 'what are you doing'])
# 划分为一个元组列
s.str.partition("you", expand=False)
'''
0           (How are , you, )
1    (What are , you,  doing)
dtype: object
'''

# 对索引进行划分
idx = pd.Index(['A 123', 'B 345'])
idx.str.partition()
'''
MultiIndex([('A', ' ', '123'),
            ('B', ' ', '345')],
           )
'''

# 文本替换

# 注意，.str.replace()方法的两个基本参数中，第一个是旧内容（希望被替换的已有内容），第二个是新内容（替换成的新内容）。
# 替换字符默认是支持正则表达式的，如果被替换内容是一个正则表达式，可以使用regex=False关闭对正则表达式的支持。
# 在被替换字符位还可以传入一个定义好的函数或者直接使用lambda。
# 另外，替换工作也可以使用df.replace()和s.replace()完成


# 带有货币符的数据
s = pd.Series(['10', '-¥20', '¥3,000'], dtype="string")
# 将人民币符号替换为空
s.str.replace('¥', '')
'''
0       10
1      -20
2    3,000
dtype: string
'''

# 如果需要数字类型，还需要将逗号剔除
s.str.replace(r'¥|,', '')  # 正则
'''
0      10
1     -20
2    3000
dtype: string
'''

# 指定替换

# str.slice_replace()可实现保留选定内容，替换剩余内容：

# 构造数据
s = pd.Series(['ax', 'bxy', 'cxyz'])
# 保留第一个字符，其他的替换或者追加T
s.str.slice_replace(1, repl='T')
'''
0    aT
1    bT
2    cT
dtype: object
'''

# 指定位置前删除并用T替换
s.str.slice_replace(stop=2, repl='T')
'''
0      T
1     Ty
2    Tyz
dtype: object
'''

# 指定区间的内容被替换
s.str.slice_replace(start=1, stop=3, repl='T')
'''
0      aT
1     bTy
2    cTyz
dtype: object
'''
# 同时替换多个字符使用字典的形式传入参数
s.str.replace({'¥': '', ',': ''}, regex=True)


#  重复替换
# 可以使用.str.repeat()方法让原有文本内容重复：
# 将整体重复两次
pd.Series(['a', 'b', 'c']).repeat(repeats=2)
'''
0    a
0    a
1    b
1    b
2    c
2    c
dtype: o    bject
'''

# 将每一行的内容重复两次
pd.Series(['a', 'b', 'c']).str.repeat(repeats=2)
'''
0    aa
1    bb
2    cc
dtype: object
'''

# 指定每行重复几次
pd.Series(['a', 'b', 'c']).str.repeat(repeats=[1, 2, 3])
'''
0      a
1     bb
2    ccc
dtype: object   
'''

# note 文本连接

# 方法s.str.cat()具有文本连接的功能，可以将序列连接成一个文本或者将两个文本序列连接在一起。
s = pd.Series(['x', 'y', 'z'], dtype='string')
print(s)
# 默认无符合连接
s_cat = s.str.cat()
print(s_cat)  # xyz

# 指定分隔符进行链接

s_cat = s.str.cat(sep='*')
print(s_cat)

# 如果序列中有空值，会默认忽略空值，也可以指定空值的占位符号：

# 带有空值的文本序列
s = pd.Series(['H', 'i', np.nan, 'k'], dtype='string')
# x*y*z
print(s)

# 用逗号连接
s_cat = s.str.cat(sep=',')
print(s_cat)  # H,i,k
# 使用连字符
s_cat = s.str.cat(sep=',', na_rep='-')
print(s_cat)  # H,i,-,k

s_cat = s.str.cat(sep=',', na_rep='j')
print(s_cat)  # H,i,j,k

# 也可以使用pd.concat()来连接两个序列
s = pd.Series(['x', 'y', 'z'], dtype='string')
t = pd.Series(['H', 'i', np.nan, 'k'], dtype='string')

concat_s = pd.concat([s, t], axis=1)
print(concat_s, type(concat_s))

# 两次链接
print(s.str.cat(concat_s, sep='-'))  # 将 s与Dataframe中的每一列都进行连接
'''
0    x-x-H
1    y-y-i
2     <NA>
dtype: string
'''

# 连接的对齐方式：
h = pd.Series(['b', 'd', 'a'],
              index=[1, 0, 2],
              dtype="string")

# 以左边的索引为准
s.str.cat(h)
s.str.cat(t, join='left')
# 以右边的索引为准
s.str.cat(h, join='right')
# 其他
s.str.cat(h, join='outer', na_rep='-')
s.str.cat(h, join='inner', na_rep='-')

# 文本查询
# 可以使用正则表达式来进行复杂的查询匹配，可以根据需要指定获得匹配后返回的数据
# .str.findall()可以查询文本中包括的内容：

# 查询特定内容
s = pd.Series(['悦颜防晒', '沁爽防晒', '蓓护防晒', '水感防晒', '磨皮水乳', '抛光水乳'])

# 查找'晒'
result = s.str.findall(r'晒')
print(result)

# 字符序列
s = pd.Series(['One', 'Two', 'Three'])
# 查询字符
s.str.findall('T')
'''
0     []
1    [T]
2    [T]
dtype: object
'''
# 操作示例
# 区分大小写，不会查出内容
s.str.findall('ONE')
# 忽略大小写
import re

s.str.findall('ONE', flags=re.IGNORECASE)
# 包含o
s.str.findall('o')
# 以o结尾
s.str.findall('o$')
# 包含多个的会形成一个列表
s.str.findall('e')
'''
0       [e]
1        []
2    [e, e]
dtype: object
'''

# 此外，还有.str.rfind()，它是从右开始匹配。


# 使用.str.find()返回匹配结果的位置（从0开始），–1为不匹配：

s.str.find('One')
'''
0    0
1   -1
2   -1
dtype: int64
'''

s.str.find('e')
'''
0    2
1   -1
2    3
dtype: int64
'''
# 文本包含
"""
.str.contains()会判断字符是否有包含关系，返回布尔序列，经常用在数据筛选中。
它默认是支持正则表达式的，如果不需要，可以关掉。
na参数可以指定空值的处理方式。
"""

# 原数据
s = pd.Series(['One', 'Two', 'Three', np.NaN])
# 是否包含检测
s.str.contains('o', regex=False)
'''
0    False
1     True
2    False
3      NaN
dtype: object
'''
# 数据查询
df = pd.read_excel('../team.xlsx')
print(df)
# 筛选出名字包含A的name
df_contain_A = df.loc[df.name.str.contains('A')]
print(df_contain_A)
# 筛选出名字包含A或者C的name
df_contain_A_C = df[df.name.str.contains('A|C')]
print(df_contain_A_C)

# 使用正则
import re

# 筛选数据
df_contain_re = df[df.name.str.contains(r'\d', regex=True)]
print(df_contain_re)

# .str.startswith()和.str.endswith()还可以指定是开头还是结尾包含：
# 原数据
s = pd.Series(['One', 'Two', 'Three', np.NaN])
s.str.startswith('O')
print(s.str.startswith('O'))
# 对空值的处理
s.str.startswith('O', na=False)
print(s.str.startswith('O', na=False))
s.str.endswith('e')
s.str.endswith('e', na=False)

# .str.match()确定每个字符串是否与正则表达式匹配：

s = pd.Series(['1', '2', '3a', '3b', '03c'], dtype="string")
print(s.str.match(r'[\d][a-z]'))

# note  文本提取 重点内容
# .str.extract()可以利用正则表达式将文本中的数据提取出来，形成单独的列。
'''
pat：分组的正则表达式模式。flags：re模块中的标志，有关详细信息，可参阅表6-1。
expand：如果值为True，则返回DataFrame；如果值为False，当只有1个分组时返回Series，当有多个分组时返回DataFrame。
'''

# 下列代码中正则表达式将文本分为两部分，第一部分匹配a、b两个字母，第二部分匹配数字，最终得到这两列。c3由于无法匹配，最终得到两列空值
s = pd.Series(['a1', 'b2', 'c3'], dtype='string')
s_extract = s.str.extract(r'([ab])(\d)', expand=True)
'''
      0     1
0     a     1
1     b     2
2  <NA>  <NA>
'''
print(s_extract)
# expand参数如果为真，则返回一个DataFrame，不管是一列还是多列；如果为假，则仅当只有一列时才会返回一个Series/Index
print(s.str.extract(r'([ab])?(\d)'))
'''
      0  1
0     a  1
1     b  2
2  <NA>  3
'''

# 取正则组的命名为列名
s.str.extract(r'(?P<letter>[ab])(?P<digit>\d)')
'''
  letter digit
0      a     1
1      b     2
2    NaN   NaN
'''
'''
`?P<letter>` 是正则表达式中的一个语法，用于给一个捕获组（capturing group）命名。这个语法的含义如下：

- `?P<name>`: 在括号中的表达式为一个捕获组，并使用 `?P<name>` 给这个捕获组命名，其中 `name` 是捕获组的名称。

在上述正则表达式中，`(?P<letter>[ab])` 使用了这个语法，它的作用是匹配字符 'a' 或 'b' 并将匹配的结果放到一个名为 `letter` 的捕获组中。
这样，你可以在提取后的结果中通过列名 `letter` 访问这个捕获组的内容。

这种命名捕获组的语法在正则表达式中是非常有用的，因为它可以让你更清晰地理解捕获组的含义，提高正则表达式的可读性。
'''

'''
需要注意的是，`.str.extract()` 方法返回的是一个新的 Series 或 DataFrame，原始的数据列并没有被修改。
如果正则表达式中有捕获组（用括号 `()` 括起来的部分），那么这些捕获组的内容会成为新的列。如果没有捕获组，那么将会返回整个匹配的字符串。
总之，`.str.extract()` 方法在从文本数据中提取有用信息时非常有用，特别是当你需要按照一定的模式提取数据时。
'''
# 匹配全部，会将一个文本中所有符合规则的内容匹配出来，最终形成一个多层索引数据：
s = pd.Series(["a1a2", "b1b7", "c1"],
              index=["A", "B", "C"],
              dtype="string")
two_groups = '(?P<letter>[a-z])(?P<digit>[0-9])'
s.str.extract(two_groups, expand=True)  # 单次匹配
s.str.extractall(two_groups)
'''
        letter digit
  match
A 0          a     1
  1          a     2
B 0          b     1
  1          b     7
C 0          c     1
'''
# 应用场景 ,将文本拆分到行上,使用,extractall函数


s = pd.Series(['qs防晒-yy防晒', 'mp水乳-pg水乳', 'ay眼霜-shc眼霜'], index=['A', 'B', 'C'], dtype='string')
print(s)

s_two_groups = s.str.extractall(r'(?P<产品缩写>[a-z]+)(?P<产品类别>\w+)')
'''
产品缩写 产品类别
  match          
A 0       qs   防晒
  1       yy   防晒
B 0       mp   水乳
  1       pg   水乳
C 0       ay   眼霜
  1      shc   眼霜
'''
print(s_two_groups)

# 提取虚拟变量

s = pd.Series(['a/b', 'b/c', np.nan, 'c'],
              dtype="string")
'''
0     a/b
1     b/c
2    <NA>
3       c
dtype: string
'''

# 可以从字符串列中提取虚拟变量，例如用“/”分隔：
s.str.get_dummies(sep='/')
'''
   a  b  c
0  1  1  0
1  0  1  1
2  0  0  0
3  0  0  1
'''

# 也可以对索引进行这种操作
idx = pd.Index(['a/b', 'b/c', np.nan, 'c'])
idx.str.get_dummies(sep='/')
'''
MultiIndex([(1, 1, 0),
            (0, 1, 1),
            (0, 0, 0),
            (0, 0, 1)],
           names=['a', 'b', 'c'])
'''

