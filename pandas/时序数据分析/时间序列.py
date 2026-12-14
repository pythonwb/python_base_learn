import pandas as pd
import datetime
import numpy as np



# 时序索引

# DatetimeIndex是时间索引对象，一般由to_datetime()或date_range()来创建


date_Series = pd.to_datetime(['11/1/2020', # 类时间字符串
                np.datetime64('2020-11-02'), # NumPy的时间类型
                datetime.datetime(2020, 11, 3)]) # Python自带时间类型

print(date_Series)
# DatetimeIndex(['2020-11-01', '2020-11-02', '2020-11-03'], dtype='datetime64[ns]', freq=None)

# date_range()可以给定开始或者结束时间，并给定周期数据、周期频率，会自动生成在此范围内的时间索引数据：,
# 输入的参数必须为3个
date_rang_s = pd.date_range(start='2023-01-01',end='2023-12-31',freq='M')
'''
DatetimeIndex(['2023-01-31', '2023-02-28', '2023-03-31', '2023-04-30',
               '2023-05-31', '2023-06-30', '2023-07-31', '2023-08-31',
               '2023-09-30', '2023-10-31', '2023-11-30', '2023-12-31'],
              dtype='datetime64[ns]', freq='M'
'''
print(date_rang_s)

#
# 默认频率为天
pd.date_range('2020-01-01', periods=10)
pd.date_range('2020-01-01', '2020-01-10') # 同上
pd.date_range(end='2020-01-10', periods=10) # 同上
'''
DatetimeIndex(['2020-01-01', '2020-01-02', '2020-01-03', '2020-01-04',
               '2020-01-05', '2020-01-06', '2020-01-07', '2020-01-08',
               '2020-01-09', '2020-01-10'],
              dtype='datetime64[ns]', freq='D')
              
'''
# Note pd.bdate_range()生成数据可以跳过周六日，实现工作日的时间索引序列：
# 频率为工作日
pd.bdate_range('2020-11-1', periods=10)
'''
DatetimeIndex(['2020-11-02', '2020-11-03', '2020-11-04', '2020-11-05',
               '2020-11-06', '2020-11-09', '2020-11-10', '2020-11-11',
               '2020-11-12', '2020-11-13'],
              dtype='datetime64[ns]', freq='B')
'''

# 创建时序数据
# 生成时序索引
tidx = pd.date_range('2020-11-1', periods=10)
# 应用时序索引
s = pd.Series(range(len(tidx)), index=tidx)
'''
2020-11-01    0
2020-11-02    1
2020-11-03    2
2020-11-04    3
2020-11-05    4
2020-11-06    5
2020-11-07    6
2020-11-08    7
2020-11-09    8
2020-11-10    9
Freq: D, dtype: int64
'''
# 如果将其作为Series的内容，我们会看到序列的数据类型为datetime64[ns]
pd.Series(tidx)
'''
0   2020-11-01
1   2020-11-02
2   2020-11-03
3   2020-11-04
4   2020-11-05
5   2020-11-06
6   2020-11-07
7   2020-11-08
8   2020-11-09
9   2020-11-10
dtype: datetime64[ns]
'''
# 创建DataFrame
tidx = pd.date_range('2023-01',periods=10)
df = pd.DataFrame({'A':range(len(tidx)),'B':range(len(tidx))[::-1]},index=tidx)
print(df)
'''
            A  B
2023-01-01  0  9
2023-01-02  1  8
2023-01-03  2  7
2023-01-04  3  6
2023-01-05  4  5
2023-01-06  5  4
2023-01-07  6  3
2023-01-08  7  2
2023-01-09  8  1
2023-01-10  9  0
'''
# 数据访问
idx = pd.date_range('1/1/2020', '12/1/2021', freq='H')
ts = pd.Series(np.random.randn(len(idx)), index=idx)
'''
2020-01-01 00:00:00   -0.151906
2020-01-01 01:00:00    1.837362
2020-01-01 02:00:00    0.921446
                         ...
2021-11-30 23:00:00    2.165372
2021-12-01 00:00:00   -1.402078
Freq: H, Length: 16801, dtype: float64
'''
# note 查询访问数据时，和 []、loc等的用法一样，可以按切片的操作对数据进行访问，如：

# 指定区间的
ts[5:10]
'''
2020-01-01 05:00:00    1.293141
2020-01-01 06:00:00   -0.343630
2020-01-01 07:00:00    1.177247
2020-01-01 08:00:00    0.048835
2020-01-01 09:00:00    0.191761
Freq: H, dtype: float64
'''
# 查询2020年1月的数据
print(ts['2020-01'])
'''
2020-01-01 00:00:00    1.817973
2020-01-01 01:00:00   -0.284781
2020-01-01 02:00:00   -0.137517
2020-01-01 03:00:00    0.391996
2020-01-01 04:00:00   -0.340017
                         ...   
2020-01-31 19:00:00   -0.588825
2020-01-31 20:00:00   -1.227758
2020-01-31 21:00:00   -2.306905
2020-01-31 22:00:00    0.471686
2020-01-31 23:00:00    1.275290
Freq: H, Length: 744, dtype: float64

'''

# 只筛选2020年的
ts['2020']
'''
2020-01-01 00:00:00   -0.151906
2020-01-01 01:00:00    1.837362
2020-01-01 02:00:00    0.921446
                         ...
2020-12-31 23:00:00    1.281032
Freq: H, Length: 8784, dtype: float64
'''
# note 还支持传入时间字符和各种时间对象：
# 指定天，结果相同
ts['11/30/2020']
ts['2020-11-30']
ts['20201130']
'''
2020-11-30 00:00:00    0.008456
2020-11-30 01:00:00    1.392987
2020-11-30 02:00:00    0.050375
...
...
2020-11-30 22:00:00    1.706308
2020-11-30 23:00:00   -0.395945
Freq: H, dtype: float64
'''

# 指定时间点
ts[datetime.datetime(2020, 11, 30)]
ts[pd.Timestamp(2020, 11, 30)] # 同上
ts[pd.Timestamp('2020-11-30')] # 同上
ts[np.datetime64('2020-11-30')] # 同上
# 0.008455884999761536

# note 使用部分字符查询一定范围内的数据：
ts['2021'] # 查询整个2021年的
ts['2021-6'] # 查询2021年6月的
ts['2021-6':'2021-10'] # 查询2021年6月到10月的
# dft['2021-1':'2021-2-28 00:00:00'] # 精确时间
# dft['2020-1-15':'2020-1-15 12:30:00']
# dft2.loc['2020-01-05']
# 索引选择器
idx = pd.IndexSlice
# dft2.loc[idx[:, '2020-01-05'], :]
# 带时区，原数据时区可能不是这个
# df['2020-01-01 12:00:00+04:00':'2020-01-01 13:00:00+04:00']

# df.truncate()作为一个专门对索引的截取工具，可以很好地应用在时序索引上：
# 给定开始时间和结束时间来截取部分时间
ts.truncate(before='2020-11-10 11:20', after='2020-12')
'''
2020-11-10 12:00:00   -0.491139
2020-11-10 13:00:00    0.249429
2020-11-10 14:00:00    1.533352
2020-11-10 15:00:00    0.069323
2020-11-10 16:00:00   -0.244138
                         ...
2020-11-30 20:00:00   -1.411992
2020-11-30 21:00:00    0.006023
2020-11-30 22:00:00    1.706308
2020-11-30 23:00:00   -0.395945
2020-12-01 00:00:00   -0.652092
Freq: H, Length: 493, dtype: float64
'''

# 类型转换
'''
由于时间格式样式比较多，很多情况下Pandas并不能自动将时序数据识别为时间类型，所以我们在处理前的数据清洗过程中，需要专门对数据进行时间类型转换。
astype是最简单的时间转换方法，它只能针对相对标准的时间格式，如以下数据的数据类型是object
'''
s = pd.Series(['2020-11-01 01:10', '2020-11-11 11:10', '2020-11-30 20:10'])
s
'''
0    2020-11-01 01:10
1    2020-11-11 11:10
2    2020-11-30 20:10
dtype: object
'''
# 从数据内容上看，s是符合时序格式的，但要想让它成为时间类型，需要用astype进行转换
# 转为时间类型
s= s.astype('datetime64[ns]')
print(s)
'''
0   2020-11-01 01:10:00
1   2020-11-11 11:10:00
2   2020-11-30 20:10:00
dtype: datetime64[ns]
'''
# 修改频率：

# 转为时间类型，指定频率为天
# s.astype('datetime64[D]')
'''
0   2020-11-01
1   2020-11-11
2   2020-11-30
dtype: datetime64[ns]
'''
# pd.to_datetime()也可以转换时间类型：
# 转为时间类型
pd.to_datetime(s)
'''
0   2020-11-01 01:10:00
1   2020-11-11 11:10:00
2   2020-11-30 20:10:00
dtype: datetime64[ns]
'''
# pd.to_datetime()还可以将多列组合成一个时间进行转换：
df = pd.DataFrame({'year': [2020, 2020, 2020],
                   'month': [10, 11, 12],
                   'day': [10, 11, 12]})
df
'''
   year  month  day
0  2020     10   10
1  2020     11   11
2  2020     12   12
'''

# 转为时间类型
pd.to_datetime(df)
pd.to_datetime(df[['year', 'month', 'day']]) # 同上
'''
0   2020-10-10
1   2020-11-11
2   2020-12-12
dtype: datetime64[ns]
'''

# 格式转换
# 如果原数据的格式为不规范的时间格式数据，可以通过格式映射来将其转为时间数据：
# 不规则格式转换
'''
%Y: 四位数的年份
%m: 两位数的月份（01 到 12）
%d: 两位数的日期（01 到 31）
%H: 小时，24小时制（00 到 23）
%M: 分钟（00 到 59）
%S: 秒（00 到 59）
'''
# 注意分隔符必须和前面的字符串保持一致
# 错误示范:NaT
print(pd.to_datetime('2023_12_12',format='%Y-%m-%d',errors='coerce'))
#正确示范,分割法保持一致
print(pd.to_datetime('2023_12_12',format='%Y_%m_%d',errors='coerce'))
# 2023-12-12 00:00:00

# 可以让系统自己推断时间格式
pd.to_datetime('20200101', infer_datetime_format=True, errors='ignore')
# datetime.datetime(2020, 1, 1, 0, 0)

# note 将errors参数设置为coerce，将不会忽略错误，返回空值
pd.to_datetime('20200101', format='%Y%m%d', errors='coerce')
# NaT

# note 列转为字符串，再转为时间类型

# pd.to_datetime(df.d.astype(str), format='%m/%d/%Y')

# 其他
pd.to_datetime('2020/11/12', format='%Y/%m/%d')
# Timestamp('2020-11-12 00:00:00')

pd.to_datetime('01-10-2020 00:00', format='%d-%m-%Y %H:%M')
# Timestamp('2010-10-01 00:00:00')

# 对时间戳进行转换，需要给出时间单位，一般为秒
pd.to_datetime(1490195805, unit='s')
# Timestamp('2017-03-22 15:16:45')
pd.to_datetime(1490195805433502912, unit='ns')
# Timestamp('2017-03-22 15:16:45.433502912')

# 时间访问器.dt

# 时间访问器.dt.<method>，用它可以以time.dt.xxx的形式来访问时间序列数据的属性和调用它们的方法，返回对应值的序列
s = pd.Series(pd.date_range('2023-11-01',freq='d',periods=10))
'''
0   2023-11-01
1   2023-11-02
2   2023-11-03
3   2023-11-04
4   2023-11-05
5   2023-11-06
6   2023-11-07
7   2023-11-08
8   2023-11-09
9   2023-11-10
dtype: datetime64[ns]
'''
print(s)
# 各天是星期几
print(s.dt.day_name())
'''
0    Wednesday
1     Thursday
2       Friday
3     Saturday
4       Sunday
5       Monday
6      Tuesday
7    Wednesday
8     Thursday
9       Friday
dtype: object
'''
# 时间访问器的一些属性和方法：
# 时间访问器操作
s.dt.date
s.dt.time
s.dt.timetz

# 以下为时间各成分的值
s.dt.year
s.dt.month
s.dt.day
s.dt.hour
s.dt.minute
s.dt.second
s.dt.microsecond
s.dt.nanosecond

# 以下为与周、月、年相关的属性
s.dt.week
s.dt.weekofyear
s.dt.dayofweek
s.dt.weekday
s.dt.dayofyear # 一年中的第几天
s.dt.quarter # 季度数
s.dt.is_month_start # 是否月第一天
s.dt.is_month_end # 是否月最后一天
s.dt.is_quarter_start # 是否季度第一天
s.dt.is_quarter_end # 是否季度最后一天
s.dt.is_year_start # 是否年第一天
s.dt.is_year_end # 是否年最后一天
s.dt.is_leap_year # 是否闰年
s.dt.daysinmonth # 当月有多少天
s.dt.days_in_month # 同上

s.dt.tz # 时区
s.dt.freq # 频率

# 以下为转换方法
s.dt.to_period
s.dt.to_pydatetime
s.dt.tz_localize
s.dt.tz_convert
s.dt.normalize
s.dt.strftime

s.dt.round(freq='D') # 类似四舍五入
s.dt.floor(freq='D') # 向下舍入为天
s.dt.ceil(freq='D') # 向上舍入为天

s.dt.month_name # 月份名称
s.dt.day_name # 星期几的名称
s.dt.start_time # 开始时间
s.dt.end_time # 结束时间
s.dt.days # 天数
s.dt.seconds # 秒
s.dt.microseconds # 毫秒
s.dt.nanoseconds # 纳秒
s.dt.components # 各时间成分的值
s.dt.to_pytimedelta # 转为Python时间格式
s.dt.total_seconds # 总秒数

# 个别用法举例
# 将时间转为UTC时间，再转为美国东部时间
s.dt.tz_localize('UTC').dt.tz_convert('US/Eastern')
# 输出时间显示格式
s.dt.strftime('%Y/%m/%d')

# 时序数据移动
# shift()方法可以在时序对象上实现向上或向下移动。
rng = pd.date_range('2020-11-01', '2020-11-04')
ts = pd.Series(range(len(rng)), index=rng)
ts
'''
2020-11-01    0
2020-11-02    1
2020-11-03    2
2020-11-04    3
Freq: D, dtype: int64
'''

# 向上移动一位
ts.shift(-1)
'''
2020-11-01    1.0
2020-11-02    2.0
2020-11-03    3.0
2020-11-04    NaN
Freq: D, dtype: float64
'''
# shift()方法接受freq频率参数，该参数可以接受DateOffset类或其他类似timedelta的对象，也可以接受偏移别名
# 向上移动一个工作日，11-01是周日
ts.shift(-1, freq='B') # B 为 BusinessDay 此处表示为工作日
'''
2020-10-30    0
2020-10-30    1
2020-11-02    2
2020-11-03    3
dtype: int64
'''

