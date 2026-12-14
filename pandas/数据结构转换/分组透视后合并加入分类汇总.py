import pandas as pd
import numpy as np
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\商品销售表.xlsx')
# print(df)
df_result = df.groupby('销售地区').apply(lambda x :x.pivot_table(index=['销售城市'],values='销售金额',aggfunc='sum',margins=True,margins_name='汇总'))
print(df_result)
