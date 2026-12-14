import pandas as pd

df = pd.read_excel(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\多级表头下删除特定的列.xlsx",header=[0,1])
print(df)
# df = df.drop(index='商家编码',columns=['在途数量','最新库存'],axis=1)
print(df.columns)
for i in df.columns:
    print(i)
    if i[0]!='Total' and i[1] in ['最新库存','在途数量','未来实际需求量']:
        df = df.drop(i,axis=1)

print(df)
df.to_excel(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\处理后.xlsx")
