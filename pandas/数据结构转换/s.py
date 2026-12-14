import pandas as pd

# 创建一个DataFrame
data = {'A': [1, 2, 3],
        'B': ['a', 'b', 'c'],
        'C': [True, False, True]}
df = pd.DataFrame(data)

# 使用df.to_list()将DataFrame转换为二维列表
data_list = df.to_dict(orient='list')

print(data_list)