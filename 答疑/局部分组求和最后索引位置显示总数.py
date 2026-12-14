import pandas as pd
import pandas as np
import os
# script_dir = os.path.dirname(__file__)
# print(script_dir)

df = pd.read_excel('./示例文件/PQ练习题，求和.xlsx',usecols=['姓名','业绩'])
print(df)
df['业绩求和'] = df.groupby('姓名')['业绩'].transform(sum)
df.loc[df.groupby("姓名").tail(1).index, "业绩求和"] = df["业绩求和"]
df.loc[df.groupby("姓名").head(-1).index, "业绩求和"] = ""
print(df)
