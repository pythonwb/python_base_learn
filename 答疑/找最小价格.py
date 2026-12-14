import pandas as pd

df = pd.read_excel('./示例文件/案例数据-找最小价格 .xlsx')

df['最小价格'] = df.filter(like='价格').min(axis=1)

min_price_col = df.filter(like='价格').idxmin(axis=1)
print(min_price_col)
df.apply(lambda x: print(x,f'x的最小价格为:{x.最小价格}', x.shift(-1),(x == x.最小价格) & (x.index != '最小价格')), axis=1)
df['最小名称'] = df.astype(str).apply(lambda x: ','.join(x.shift()[(x == x.最小价格) & (x.index != '最小价格')]),axis=1)
# df['最小名称'] = df.astype(str).apply(
#     lambda x: ','.join(x.shift()[x[x == v].index[0]] for v in x.values if v == x.最小价格 and v.index != '最小价格'),
#     axis=1)
print(df)

x=['A','B','C','D']
s=pd.Series(x)
print(s)
s2=s.shift()
print(s2)