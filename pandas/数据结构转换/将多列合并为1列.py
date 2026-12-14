import pandas as pd

# 创建一个示例DataFrame
data = {
    'A': [1, 2, 3],
    'B': [4, 5, 6],
    'C': [7, 8, 9]
}
df = pd.DataFrame(data)

# 使用stack()函数将列堆叠为行
stacked_df = df.stack()

print("Original DataFrame:")
print(df)

print("\nStacked DataFrame:")
print(stacked_df)
