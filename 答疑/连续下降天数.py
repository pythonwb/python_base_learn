import pandas as pd
df = pd.read_excel(r"C:\Users\USER\OneDrive\BI-demo\数据源\连续下降指标.xlsx")
df['日期']=pd.to_datetime(df['日期'])
# print(df.groupby('商品名称')['日期'].max())
# # 最新日期的GMV
df2 = df[df.日期 == df.日期.max()]

print(df)
print(df2)
