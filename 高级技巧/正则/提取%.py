import re
import pandas as pd

df = pd.read_excel(
    r"C:\Users\USER\OneDrive\py_learn\pythonProject1\高级技巧\正则\没有规则文本中只提取^1数值 的副本.xlsx",
    usecols=['文本'])
text = 'GB18401-2003B类;FZ/T81006-2007;63%棉;35%涤纶;2%氨纶;'
result = re.findall(r'\d+%', text)
print(result)
# print(df)
df['news'] = df.文本.apply(lambda x: re.findall(r'\d+%', x))
for i in range(df['news'].apply(len).max()):  # 判断列表的最大长度为多少,进而决定分割为多少列
    # 第i列的索引不能超过总的列表长度,否则就为空
    df[f'Column{i + 1}'] = df['news'].apply(lambda x: x[i] if i < len(x) else '')

df.drop(columns=['news'], inplace=True)

print(df)
