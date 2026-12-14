import pandas as pd

# 创建示例DataFrame
data = {'A': [1, 2, 3, 4],
        'B': ['a', 'b', 'c', 'd']}
df = pd.DataFrame(data)

# 删除索引为2的行
df = df.drop(2)

# 打印结果
print(df)
