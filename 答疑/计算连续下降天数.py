import pandas as pd
import numpy as np

# 方法一

df = pd.read_csv('./示例文件/计算连续下降天数.csv', encoding='gbk')
df['日期'] = pd.to_datetime(df['日期'], format='%Y/%m/%d')
df.sort_values('日期', inplace=True, ascending=True)
df['股价状态'] = (df['股价'] < df['股价'].shift(1))
df['连续下降天数'] = np.where(df['股价状态']!=df['股价状态'].shift(1), df.groupby(['股价状态'])['股价状态'].cumsum(),0)
print(df)

# 方法二
df = pd.read_csv('./示例文件/计算连续下降天数.csv', encoding='gbk')
df['日期'] = pd.to_datetime(df['日期'], format='%Y/%m/%d')
df['非下跌']= df.股价- df.股价.shift(1).fillna(0)>= 0
df['非下跌日期']= df.loc[df.非下跌,'日期']
df['非下跌日期']= df['非下跌日期'].fillna(method='ffill')
df['连续下跌']=(df.日期-df.非下跌日期).dt.days
print(df)
