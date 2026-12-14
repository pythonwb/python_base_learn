import pandas as pd

df = pd.read_excel('./示例文件/找路径.xlsx')
print(df)
df['path']=df.path.astype('str')
df['first']=df.path.apply(lambda x :x.split('->')[0])
df['tag']=df.groupby(['code','name','first'])['level'].transform('max')
df['是否保留'] = df.apply(lambda row: '是' if row['level'] == row['tag'] and row['level']!=0 else '否', axis=1)
print(df)
