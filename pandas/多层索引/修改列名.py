import pandas as pd
# 索引的重命名,df.rename_axis方法
df = pd.read_excel('./team.xlsx')
print(df)

# 默认为修改行索引
data = df.set_index('name')
# note :修改索引名
# 将data的索引改名为student_name
print(data)
data= data.rename_axis("student_name")
print(data)
# NOte: 修改列名,使用df,rename,使用字典做映射mapper传入参数
data2 = df.rename({'Q1':'季度一'},axis='columns')
print(f"data2:{data2}")
