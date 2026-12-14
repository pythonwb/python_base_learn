import pandas as pd
import numpy as np

df1 = pd.read_excel(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\费用预算表.xlsx",usecols=[0,1])[0:5].T.reset_index().iloc[:,1:]
df1.columns=df1.iloc[0]
df1 = df1[1:].reset_index()
df2 = pd.read_excel(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\费用预算表.xlsx",skiprows=7)
print(df1)
print(df2)
df3 = pd.concat([df1,df2],axis=1)
df3 = df3.iloc[:,1:-2]
df3 = df3[~(df3['科目编码']=='合计')]
print(df3)

