import pandas as pd
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\筛选最大4个.xlsx',usecols=range(1,6))
df = df[df.周.apply(lambda x:x in df['周'].unique()[-4:])]
print(df)