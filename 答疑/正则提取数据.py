import pandas as pd
import re

df = pd.read_excel('./示例文件/正则提取数据.xlsx',usecols=[0]).head(4)
print(df)
df['提取内容']=df.文本.apply(lambda x:re.findall(r'(\(.+\))',x[-9:])[0])
df['提取内容3']=df.文本.apply(lambda x:re.findall(r'(\(.+?\))',x)[0])


print(df)
