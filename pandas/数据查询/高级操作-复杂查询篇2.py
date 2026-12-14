import numpy as np
import pandas as pd

#  pandas 取 行 列的注意对象
df = pd.read_excel('https://www.gairuo.com/file/data/dataset/team.xlsx')
print(df)
print(type(df))

#  逻辑运算/布尔运算
print(df.Q1 > 90)
print(df[df.Q1 > 90])

print(df.index == 1)  # 针对索引的逻辑运算会产生一个array数组,该数组由布尔值组成

print(df[['Q1', 'Q4']] > 60)

# 多条件的组合运算
print((df.Q1 > 60) & (df['team'] == 'C'))  # Q1成绩>60的C组成员
print(f"这是一条虚假的分割线{'-' * 88}")
# 切片[],.loc[] ,.iloc[] 均支持上面所说的逻辑表达式
# 下面将返回一样的结果
filter_condition = (df.Q1 > 90) & (df['team'] == 'C')  # 限定条件做布尔运算

print(df[filter_condition])

print(f"这是一条虚假的分割线{'-' * 88}")

print(df.loc[filter_condition])

print(f"这是一条虚假的分割线{'-' * 88}")

# print(df.iloc[filter_condition])

# any 与 all,对逻辑进行计算后的布尔序列再进行判断.它们还可以传入axis参数的值用于指定判断的方向
# any 方法如果至少有一个值为 True 是便为 True，all 需要所有值为 True 才为 True。它们可以传入 axis 为 1，会按行检测,默认为0列方向。
# Q1 Q2 成绩全超过80 分的
print(df[(df.loc[:, ['Q1', 'Q2']] > 80).all(1)])
# print(df[(df.loc[:, ['Q1', 'Q2']] > 80).any(1)])
# Q1 Q2 成绩至少有超过 80 分的
print(df[(df.loc[:, ['Q1', 'Q2']] > 80).any(axis=1)])

# 函数筛选
"""
可以在表达式处使用lambda函数,默认变量是其操作的对象,
如果操作对象是DataFrama ,那么这个默认变量就是DataFrame 
如果操作对象是Series ,那么这个默认变量就是Series
"""
# 查询最大索引的值
print(df.Q1[lambda s: max(s.index)])  # 21
# 计算最大值
print(max(df.Q1.index))  # 99

print(df[df.Q1.index == 99])

print(f"这是一条虚假的分割线{'-' * 88}")

print(df.Q1[df.index == 99])

# 示例
print(df[lambda df: df['Q1'] == 80])  # Q1 等于80的
print(df.loc[lambda df: df['Q1'] == 8, ['Q1', 'Q2']])  # Q1等于8的,那么就提取对应Q1,Q2的值
print(df.columns)
print(df.loc[:, lambda df: df.columns.str.len() == 4])  # 选取所有的行,以及列名长度为4的列
print(df.loc[:, lambda df: [i for i in df.columns if 'Q' in i]])  # 选取所有包含'Q' 的列
print(df.loc[:3, lambda df: df.columns.str.len() == 2])  # 列名长度为2的前4行数据

# 比较函数
# isin函数
print(df.loc[df.team.isin(["A", "C"])])  # 选取AC两个小组的成员
print(df[df.team.isin(["A", "C"])][:3])  # 选取AC两个小组的成员的前三个
print(df[df.isin({'team': ["A", "C"], 'Q1': [36, 90]})])  # 多条件的复杂查询,其他值为 NaN

# note:查询函数 query
"""
下面是 `df.query()` 方法的一般语法：
df.query(expr, inplace=False, **kwargs)
- `expr`（必需）：一个字符串，表示要应用于数据帧的查询表达式。
查询表达式可以包含列名、比较操作符（如 `==`、`>`、`<`、`>=`、`<=`、`!=`）
逻辑操作符（如 `and`、`or`、`not`）和常量值。
`df.query()` 方法提供了一种简洁且直观的方式来筛选数据帧中的数据，尤其适用于处理大型数据集和复杂的查询条件。
"""
# df.query()使用布尔表达式的形式查询DataFrame 的列,表达式是一个字符串,类似于SQL中的where从句
print(df.query('Q1>60'))  # 查询Q1大于60的
print(df.query('Q1+Q2>180'))  # 查询Q1+Q2大于180的
# note 连接符: & 和 |
print(df.query('Q1>90 & team =="C"'))  # 查询Q1>90的C组成员
print(df.query('Q1>Q2>Q3>Q4'))
print(df.query('(Q1<50)&(Q2>40) and (Q3>90)'))
print(df.query('team not in ["A","E","B"]'))
df.query('name.str.contains("am")')  # 包含 am 字符

# 对于名称中带有空格的列,可以使用反引号引起来
# print(df.query('B == `team name`'))
# note 还支持使用@符号引入变量:
# 支持传入变量,如大于平均分40分的
a = df.Q1.mean()
print(df.query('Q1>@a+40'))
print(df.query('Q1>Q2+@a'))

# df.eval()与 df.query()类似,也可以用于表达式筛选
print(df[df.eval("Q1>90>Q3>10")])

# note 筛选 df.filter()
# df.filter() 可以对行名和列名进行筛选,支持模糊匹配和正则表达式
print(df.filter(items=['Q1', 'Q2']))  # 选择Q1Q2两列
print(df.filter(regex="Q", axis=1))  # 列名包含Q的列
print('-' * 50)
print(df.filter(regex='e$', axis=1))  # 以e结尾的列
print(df.filter(regex='1$', axis=0))  # 以1 结尾索引名
# 索引中以2开头,列名中有Q的
print(df.filter(regex='^2', axis=0).filter(like='Q', axis=1))
# note 新建一个df案例,使用filter 对多层索引进行筛选
arrays = [ ['基本信息', '基本信息', '基本信息', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业收入（含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利（不含税）', '营业毛利率%', '营业毛利率%', '营业毛利率%', '营业毛利率%', '营业毛利率%', '营业毛利率%'],
      ['门店编码', '门店名称', '招商大类', '今年(2023/12)', '去年(2022/12)', '同比差额', '同比增长率%', '今年累计', '去年累计', '累计同比差额', '累计同比增长率%', '今年(2023/12)', '去年(2022/12)', '同比差额', '同比增长率%', '今年累计', '去年累计', '累计同比差额', '累计同比增长率%', '今年(2023/12)', '去年(2022/12)', '同比差额', '今年累计', '去年累计', '累计同比差额']]
index = pd.MultiIndex.from_arrays(arrays, names=(0, 1))

df = pd.DataFrame(np.random.randint(0, 100, size=(3, 25)), index=['门店1', '门店2', '门店3'], columns=index)
print(df.columns)
# 筛选出营业收入(含税) 包含 "今年"的二级标题列
# df_filter=df.filter(regex=('营业收入(含税) .今年.*'), axis=1)
# print(df_filter)
df_filter = df.filter(regex='营业收入（含税）.*今年.*', axis=1) #  多层索引结构是一个元组,直接把索引内容当做一个字符串去匹配就行
# 使用like进行模糊匹配
df_filter2=df.filter(like='营业收入')
# note like 和正则匹配不能同时进行
# df_filter3 = df.filter(regex='.*今年.*',like='营业收入') # 报错:TypeError: Keyword arguments `items`, `like`, or `regex` are mutually exclusive
print(df_filter2)
print(df_filter)


# 按照数据类型进行查询
"""
按数据类型
可以只选择或者排除指定类型数据：
"""
df.select_dtypes(include=['float64'])  # 选择 float64 型数据
df.select_dtypes(include='bool')
df.select_dtypes(include=['number'])  # 只取数字型
df.select_dtypes(exclude=['int'])  # 排除 int 类型
df.select_dtypes(exclude=['datetime64'])

# lecto 练习
'''
查询患有 I 类糖尿病的患者 ID （patient_id）、患者姓名（patient_name）以及其患有的所有疾病代码（conditions）。
I 类糖尿病的代码总是包含前缀 DIAB1 。
'''
patients = pd.DataFrame({'patient_id': list('12345'), 'patient_name ': ['Daniel', 'Alice', 'Bob', 'George', 'Alain'],
                         'conditions': ['YFEV COUGH', ' ', 'DIAB100 MYOP', 'ACNE DIAB100', 'DIAB201']})
# df = df.set_index('patient_id')

print(patients)
# con = patients.conditions.str.extract(r'[DIAB1].*')
con = patients.conditions.str.contains(r'\b[DIAB1]', regex=True)
print(con)

# df = patients.query("conditions.str.contains('DIAB1')")
# note 在contains 中使用正则表达式
df = patients[patients.conditions.str.contains(r'\bDIAB1', regex=True)]
print(df)
# df2 =df.loc[['patient_id','patient_name','conditions']]
# print(df2)


#
'''
np.where()是NumPy的一个功能，虽然不是Pandas提供的，但可以弥补df.where()的不足，
所以有必要一起介绍。df.where()方法可以将满足条件的值筛选出来，将不满足的值替换为另一个值，但无法对满足条件的值进行替换，
而np.where()就实现了这种功能
，达到SQL中if（条件，条件为真的值，条件为假的值）的效果。np.where()返回的是一个二维array：
'''
# 小于60分为不及格
np.where(df>=60, '合格', '不合格')
'''
array([['合格', '不合格', '不合格', '合格'],
       ['不合格', '不合格', '不合格', '不合格'],
       ['不合格', '合格', '不合格', '合格'],
       ['合格', '合格', '合格', '合格'],
       ['合格', '不合格', '合格', '合格'],
       ....
       ['不合格', '不合格', '不合格', '不合格'],
       ['合格', '合格', '不合格', '不合格'],
       ['不合格', '合格', '不合格', '合格'],
       ['不合格', '不合格', '不合格', '合格']], dtype='<U3')
'''
# 让df.where()中的条件为假，从而应用np.where()的计算结果
df.where(df==9999999, np.where(df>=60, '合格', '不合格'))
'''
       Q1     Q2     Q3     Q4
0     合格  不合格  不合格    合格
1   不合格  不合格  不合格  不合格
2   不合格    合格  不合格    合格
3     合格    合格    合格    合格
4     合格  不合格    合格    合格
..   ...    ...    ...    ...
95  不合格  不合格   合格    合格
96  不合格  不合格  不合格  不合格
97    合格    合格  不合格  不合格
98  不合格    合格  不合格    合格
99  不合格  不合格  不合格    合格

[100 rows x 4 columns]
'''
(
    df.assign(avg=df.mean(1)) # 计算一个平均数
    # 通过np.where()及判断平均分是否及格
    .assign(及格=lambda d: np.where(d.avg>=60, '是', '否'))
)
'''
    Q1  Q2  Q3  Q4    avg 及格
0   89  21  24  64  49.50  否
1   36  37  37  57  41.75  否
2   57  60  18  84  54.75  否
3   93  96  71  78  84.50  是
4   65  49  61  86  65.25  是
..  ..  ..  ..  ..    ... ..
95  48  59  87  74  67.00  是
96  21  31  30  43  31.25  否
97  98  93   1  20  53.00  否
98  11  74  58  91  58.50  否
99  21  43  41  74  44.75  否

[100 rows x 6 columns]
'''