import numpy as np
import pandas as pd

# 读取Excel文件并进行清洗
df = pd.read_excel('./示例文件/清洗题目.xlsx', usecols=range(4)).dropna(how="all").T.reset_index(drop=True)
df_s = df.stack().reset_index()
df_s[['信息', '值']] = df_s[0].str.split(":", expand=True)
df_s['姓名'] = df_s[0].apply(lambda x: x if '姓名' in x else None).ffill()
df_pivot = df_s.pivot_table(columns='信息', values="值", index="姓名", aggfunc="first", fill_value="")
res = df_pivot[['姓名', '年龄', '成绩', '班级', '科目', '爱好', '特长']].reset_index(drop=True)
print(res)
