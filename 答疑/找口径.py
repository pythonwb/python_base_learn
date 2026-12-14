import pandas as pd

df = pd.read_excel('./示例文件/找口径.xlsx')
df['rs'] = df['数据源'].str.extract(r'(\d+-\d+/\d+|\d+"|\d+)')
print(df)
