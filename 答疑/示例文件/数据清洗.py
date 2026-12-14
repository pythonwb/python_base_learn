import numpy as np
import pandas as pd



df = pd.read_excel('../示例文件/清洗题目.xlsx', usecols=range(4))
# print(df)
# 将df 变为 array
print(df.to_numpy())
print(df.shape[1])
df_numpy = df.to_numpy()
print(df_numpy.shape)
tmp_array_lst = (np.array_split(df_numpy,df.shape[1]))
vs_array = np.vstack(tmp_array_lst)
tmp_df = pd.DataFrame(vs_array).T.dropna(how="all")
tmp_df=tmp_df.apply(lambda x:x.dropna().str.split(":",expand=True).set_index(0).T,axis=1)
print(tmp_df)

# print(tmp_array_lst)
# for i in tmp_array_lst:
#     print(i)
#     print("*" * 88)
print(type(tmp_array_lst))
print("*"*88)
print(vs_array)
print(vs_array.shape)