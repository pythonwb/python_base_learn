'''
expanding函数用于计算累积的统计指标，例如累积和、累积平均值等。
expanding函数会在数据集中按顺序逐步扩展计算统计指标，直到覆盖整个数据集。
'''
import pandas as pd

data = {'value': [1, 2, 3, 4, 5]}
df = pd.DataFrame(data)

# 计算累积和
df['cumulative_sum'] = df['value'].expanding().sum()

# 计算累积平均值
df['cumulative_mean'] = df['value'].expanding().mean()

print(df)
