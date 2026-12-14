import pandas as pd

# 创建时间差
# pd.Timedelta()对象表示时间差，也就是时长，以差异单位表示，例如天、小时、分钟、秒等。它们可以是正数，也可以是负数。

# 两个固定的时间相减会产生时间差
datetime_diff = pd.Timestamp('2023-10-24 15')-pd.Timestamp('2023-10-1 14')
# 23 days 00:00:00
print(datetime_diff)
# 按以下格式传入字符串
# 一天
pd.Timedelta('1 days')
# Timedelta('1 days 00:00:00')

pd.Timedelta('1 days 00:00:00')
# Timedelta('1 days 00:00:00')

pd.Timedelta('1 days 2 hours')
# Timedelta('1 days 02:00:00')

pd.Timedelta('-1 days 2 min 3us')
# Timedelta('-2 days +23:57:59.999997'

# note: 用关键字参数指定时间：
print(pd.Timedelta(days=5,hours=5,minutes=5,seconds=5))
# 5 days 05:05:05
pd.Timedelta(days=5, seconds=10)
# Timedelta('5 days 00:00:10')

pd.Timedelta(minutes=3, seconds=2)
# Timedelta('0 days 00:03:02')

# note 可以将指定分钟转换为天和小时
pd.Timedelta(minutes=3242)
# Timedelta('2 days 06:02:00')

# 使用带周期量的偏移量别名：

# 一天
pd.Timedelta('1D')
# Timedelta('1 days 00:00:00')

# 两周
pd.Timedelta('2W')
# Timedelta('14 days 00:00:00')

# 一天零2小时3分钟4秒
# pd.Timedelta('1D2H3M4S')

# 负值：
# 负值
pd.Timedelta('-1min')
# Timedelta('-1 days +23:59:00')


# 空值，缺失值
pd.Timedelta('nan')
# NaT

# pd.Timedelta('nat')
# NaT

# 使用时间偏移对象DateOffsets (Day, Hour, Minute, Second, Milli, Micro,Nano)直接创建：
# 两分钟
two_m = pd.Timedelta(pd.offsets.Minute(2))
# 0 days 00:02:00
print(two_m)
# 3天
three_days = pd.Timedelta(pd.offsets.Day(3))
# 3 days 00:00:00
print(three_days)

# 另外，还有一个pd.to_timedelta()可以完成以上操作，不过根据语义，它会用在时长类型的数据转换上。
pd.to_timedelta(pd.offsets.Day(3))
# Timedelta('3 days 00:00:00')

pd.to_timedelta('15.5min')
# Timedelta('0 days 00:15:30')

pd.to_timedelta(124524564574835)
# Timedelta('1 days 10:35:24.564574835')


#如时间戳数据一样，时长数据的存储也有上下限
pd.Timedelta.min
# Timedelta('-106752 days +00:12:43.145224')
pd.Timedelta.max
# Timedelta('106751 days 23:47:16.854775')
# 如果想处理更大的时长数据，可以将其转换为一定单位的数字类型。

# note 时长的加减
# 时长可以相加，多个时长累积为一个更长的时长
# 一天与5个小时相加
pd.Timedelta(pd.offsets.Day(1)) + pd.Timedelta(pd.offsets.Hour(5))
# Timedelta('1 days 05:00:00')

# 一天与5个小时相减
pd.Timedelta(pd.offsets.Day(1)) - pd.Timedelta(pd.offsets.Hour(5))
# Timedelta('0 days 19:00:00')

# 固定时间与时长相加或相减会得到一个新的固定时间：
# 11月11日减去一天
pd.Timestamp('2020-11-11') - pd.Timedelta(pd.offsets.Day(1))
# Timestamp('2020-11-10 00:00:00')

# # 11月11日加3周
pd.Timestamp('2020-11-11') + pd.Timedelta('3W')
# Timestamp('2020-12-02 00:00:00')


# note 时长的属性

# 时长数据中我们可以解析出指定时间计数单位的值，比如小时、秒等，这对我们进行数据计算非常有用。

tdt = pd.Timedelta('10 days 9 min 3 sec')
tdt.days # 10
tdt.seconds # 543
(-tds).days # -11   
tdt.value # 864543000000000（时间戳）