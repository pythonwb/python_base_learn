"""
`df.where(df['金牌数'] > 30)` 和 `df[df['金牌数'] > 30]` 在功能上是有一些差异的。

1. `df.where(df['金牌数'] > 30)`：
   - 对于不满足条件的行，将其对应的元素替换为 NaN。
   - 返回的 DataFrame 保持原始的行列结构，但是不满足条件的行会被填充为 NaN。

2. `df[df['金牌数'] > 30]`：
   - 仅返回满足条件的行，而不会包含不满足条件的行。
   - 返回的 DataFrame 只包含满足条件的行，行索引会被重新设置。

下面是一个示例来说明两者的差异：
"""
import pandas as pd

data = {'姓名': ['小明', '小红', '小李', '小刚'],
        '金牌数': [25, 35, 40, 15]}

df = pd.DataFrame(data)

# 使用 df.where(df['金牌数'] > 30)
filtered_df_1 = df.where(df['金牌数'] > 30)
print(filtered_df_1)
'''
    姓名   金牌数
0  NaN   NaN
1   小红  35.0
2   小李  40.0
3  NaN   NaN
'''

# 使用 df[df['金牌数'] > 30]
filtered_df_2 = df[df['金牌数'] > 30]
print(filtered_df_2)
'''
   姓名  金牌数
1  小红   35
2  小李   40
'''
#
# `df.where(df['金牌数'] > 30)` 返回了与原始 DataFrame 相同的行列结构，但是不满足条件的行被填充为 NaN。
# 而 `df[df['金牌数'] > 30]` 只返回满足条件的行，并重新设置了行索引。
