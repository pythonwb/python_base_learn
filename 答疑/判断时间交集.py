import pandas as pd
import numpy as np


df = pd.read_excel('./示例文件/判断时间交集案例数据.xlsx', usecols=[0, 1, 2])
# df['合同开始时间'] = pd.to_datetime(df['合同开始时间'], format='%Y-%m-%d')
# df['合同结束时间'] = pd.to_datetime(df['合同结束时间'], format='%Y-%m-%d')
df['是否与23年存在交集'] = np.where((df['合同开始时间'] <= pd.Timestamp('2023-12-31')) & (df['合同结束时间'] >= pd.Timestamp('2023-01-01')), '有关', '无关')

print(df)
print(df[df['是否与23年存在交集']=='有关'].合同号.count())