import pandas as pd
dict_da={'数字1':[1,2,3,4,5,6],'数字2':[2,1,5,2,4,7]}
df =pd.DataFrame(dict_da)
# print(df)
df['大小判断']=(df['数字1']>df['数字2'])
df['累计求和']=df.大小判断.cumsum(axis=0)
df['累计求和2']=df.groupby(['大小判断'])['大小判断'].cumsum(axis=0)
print(df)
df = df.sort_values('大小判断')
print(df)
