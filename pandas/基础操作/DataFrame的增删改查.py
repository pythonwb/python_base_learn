import pandas as pd
import numpy as np

df = pd.read_csv("../东京奥运会奖牌数据.csv")  # 如果未联网可以使用这条命令加载数据
print(df)

# 修改列名
# 将原 `df` 列名 `Unnamed: 2`、`Unnamed: 3`、`Unnamed: 4` 修改为 `金牌数`、`银牌数`、`铜牌数`
df.rename(columns={'Unnamed: 2': '金牌数', 'Unnamed: 3': '银牌数', 'Unnamed: 4': '铜牌数'}, inplace=True)

# 2 - 数据修改｜行索引
# 将第一列（排名）设置为索引
df.set_index('排名', inplace=True)
print(df)

# 修改索引名
df.rename_axis('金牌排名', inplace=True)
print(df)

# 4 - 数据修改｜修改值
# 将 ROC（第一列第五行）修改为 俄奥委会
df.loc[5, '国家奥委会'] = '俄奥委会'
print(df)

# 5 - 数据修改｜替换值（单值）
# 将金牌数列的数字 0 替换为 无
# df.金牌数[df.金牌数 == 0] = '无'

# df['金牌数'].replace(0,'无',inplace=True)

# 6 - 数据修改｜替换值（多值）
# 同时替换
# 将 无 替换为 缺失值
# 将 0 替换为 None
# 注意：缺失值的 Nan 该怎么生成？
df.replace(['无', 0], [np.nan, 'None'], inplace=True)

# 修改数据类型
# df['金牌数'] = df['金牌数'].fillna('0').astype(int)

# 新增数据
# 9 - 数据增加｜新增列（固定值）
# 新增一列 比赛地点，值为 东京
df['举办地点'] = '东京'
df.insert(8, '举办地点2', value='北京')  # 在指定位置处插入
df3 = df.assign(举办地点3='广州')  # 注意第一个参数不用加引号
print(df)
print("-" * 99)

print("-" * 99)
print(df3)
print(df.dtypes)
df[['金牌数', '银牌数', '铜牌数']] = df[['金牌数', '银牌数', '铜牌数']].astype(str)
print(df.dtypes)
# 执行表达式 df.eval
# 增加一列奖牌总数
df.eval('奖牌总数 = 金牌数 + 银牌数 + 铜牌数')
print(type(df))
# 增加行
# 合并追加
# df_new = df._append(pd.DataFrame(np.array([i for i in range(len(df.columns))]).reshape((1, 14)), columns=df.columns))


# 使用loc[]指定索引给出所有列的值来增加一行数据
df = pd.read_excel('https://www.gairuo.com/file/data/dataset/team.xlsx')
df.loc[100] = ['tom', 'A', 55, 77, 999, 78]
print(df)
df.loc[101] = {'name': 'Jack', 'team': 'E', 'Q1': 55, 'Q2': 789}  # 指定列 ,无数据列值为NaN
print(df)
df.loc[df.shape[0] + 1] = ['Marry', 'C', 34, 657, 777, 999]  # 自动增加索引
print(df)
# 批量操作可使用迭代
