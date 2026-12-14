import pandas as pd

df = pd.read_excel('./示例文件/pq转换题增加本期总计和年总计.xlsx', usecols=range(0, 3))
df = df[df['摘要'].notnull()]
print(df)
# 按照日期和摘要进行分组，计算本期合计和年合计
grouped = df.groupby(['日期', '摘要'])
df['本期合计'] = grouped['金额'].transform('sum')
df['年合计'] = grouped['金额'].cumsum()
# 按照日期和摘要进行分组，计算本期合计和年合计
df['本期合计'] = grouped['金额'].transform('sum')
df['年合计'] = df['金额'].cumsum()
print(df)

# 添加本期合计和年合计行
result = pd.DataFrame(columns=['日期', '摘要', '金额'])
for name, group in df.groupby(['日期', '摘要']):
    print(type(group),group)
    result = pd.concat([result, group, pd.DataFrame([['', '本期合计', group['本期合计'].iloc[0]], ['', '年合计', group['年合计'].iloc[-1]]], columns=['日期', '摘要', '金额'])])

res =result.iloc[:,0:3]
res['日期'] = pd.to_datetime(res['日期'],errors='coerce')
# res['日期'] = res['日期'].strftime('%Y-%m-%d')
print(res)

# print(pd.DataFrame([['a',11,'b',33],['c',22,'d',55]],columns=['c1','c2','c3','c4']))