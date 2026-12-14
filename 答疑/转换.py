import pandas as pd

# 读取数据
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\转换.xlsx', header=[0, 1])
df_t = df.T
print(df_t)
# for index,row in df_t.iterrows():
#     if row.isna().all():
#         print('空值')
#     else:
#         print(row)

# df2 = df_t.loc[lambda df_t : [ row.isna().all() for index,row in df_t.iterrows()]]
# print(df2)
df_filtered = df_t.loc[~df_t.apply(lambda row: row.isna().all(), axis=1)]
is_numeric_row = df_filtered.applymap(lambda x: isinstance(x, (int, float)))
df_filtered= df_filtered[~is_numeric_row.all(axis=1)]

print(df_filtered)
