import pandas as pd
import numpy as np

# 定义一个时间
# pd.Timestamp() 是定义时间的主要函数，代替 python 中的 datetime.datetime 对象。

# 使用 python 的 datetime 库

import datetime

# 至少需要年月日
pd.Timestamp(datetime.datetime(2020, 6, 8))
# Timestamp('2020-06-08 00:00:00')
pd.Timestamp(datetime.datetime(2021, 2, 9))


# 指定是时分秒
pd.Timestamp(datetime.datetime(2020, 6, 8, 16, 17, 18))
# Timestamp('2020-06-08 16:17:18')
pd.Timestamp(datetime.datetime(2021, 2, 6, 4, 5, 6))



# 指定时间字符串
print(pd.Timestamp(2021,9,23))
# Timestamp('2012-05-01 00:00:00')
pd.Timestamp('2017-01-01T12')
# Timestamp('2017-01-01 12:00:00')
# 指定时间位置数字
# 可以依次定义 year, month, day，hour, minute, second, microsecond：
pd.Timestamp(2012, 5, 1)
# Timestamp('2012-05-01 00:00:00')
pd.Timestamp(2017, 1, 1, 12)
# Timestamp('2017-01-01 12:00:00')
pd.Timestamp(year=2017, month=1, day=1, hour=12)
# Timestamp('2017-01-01 12:00:00')























#  pd.date_range()方法,
#  start :开始日期,end :结束日期 , periods:周期(periods为几就显示几个周期的时间), freq = ['Y','M','D'....等其他诸多单位类型]
data_range = pd.date_range(start='2019-1-2', end='2023-06-06', freq="M")
data_range1 = pd.date_range(start='2019-1-2', end='2023-06-06', freq="10M")  # 前面加数量单位表示间隔多少个数量周期,此处表示间隔10个月
data_range2 = pd.date_range(start='2023-12-01', periods=5)  # 开始日期后的多少个周期时间,默认为day
data_range3 = pd.date_range(end='2023-12-01', periods=5, freq='Y')  # 在结束日期之前的五个周期,默认为day
data_range4 = pd.date_range(start='2019-1-1', periods=5, freq="10M")
print(data_range)
print(type(data_range))
print(data_range1)
print(data_range2)
print(data_range3)
print(data_range4)

print("-" * 89)
# resmaple(),时间重采样,resample() 是一个基于时间的分组依据，后面是每个分组的聚合方法。
"""
重采样：指的是将时间序列从一个频率转化为另一个频率进行处理的过程，将高频率数据转化为低频率数据为降采样，低频率转化为高频率为升采样
pandas提供了一个resample的方法来帮助我们实现频率转化
"""
rng = pd.date_range(start='2012/1/1', periods=1000, freq='S')
print(rng)
ts = pd.Series(np.random.randint(0, 500, len(rng)), index=rng)
print(ts)
# print(np.random.randint(2,10,8))
# 每5分钟进行一次聚合
print(ts.resample('5Min').sum())

# 重采样功能非常灵活，您可以指定许多不同的参数来控制频率转换和重采样操作。

# 通过分派可用的任何函数（类似于 grouby）都可以作为返回对象的方法，包括 sum，mean，std，sem，max，min，mid，median，first，last，ohlc：
ts.resample('5Min').mean()  # 平均
ts.resample('5Min').max()  # 最大值

print("-" * 89)
# pd.PeriodIndex  可理解为时间段
file_path = './BeijingPM20100101_20151231.csv'
df = pd.read_csv(file_path)
print(df.head())
print(df.info())
# 语法结构:
# periods = pd.PeriodIndex(year=data['year'],month = data['month'],day = data['day'],hour = data['hour'],freq='H')
# 效果:把分开的时间字符串处理为标准化的pandas的时间类型
period = pd.PeriodIndex(year=df['year'], month=df['month'], day=df['day'], hour=df['hour'], freq="h")
print(period)
print(type(period))
df['date_time'] = period
print(df)

# 将date_time 设置为索引
df.set_index('date_time', inplace=True)
print(df)
