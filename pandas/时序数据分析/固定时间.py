# 在计算机中，时间多用时间戳来表示。
# 时间戳（Timestamp）是指格林威治时间1970年1月1日00时00分00秒起至当下的总秒数。
# 它是一个非常大的数字，一直在增加，
# 如1591684854代表北京时间2020/6/9 14:40:54。
# 那么1970年以前的时间怎么表示呢？用负数，如–1591684957代表1919/7/26 2:17:23

import datetime as dt
import pandas as pd

# 当前时间

current_time = dt.datetime.now()
# 2023-10-23 14:52:09.135823
print(current_time)

# 指定时间,2023年12月1号,12时5分55秒
def_time = dt.datetime(2023,12,1,12,5,55)
# 2023-12-01 12:05:55
print(def_time)

# 指定时间,圣诞节
Christma_time = dt.datetime(year=2023,month=12,day=25)
# 2023-12-25 00:00:00
print(Christma_time)

# 创建时间点

# pd.Timestamp()是Pandas定义时间的主要函数，代替Python中的datetime.datetime对象。下面介绍它可以传入的内容。
import datetime
# 至少需要年、月、日
print(pd.Timestamp(datetime.datetime(2022,6,8)))
# Timestamp('2020-06-08 00:00:00')

# 指定时、分、秒
print(pd.Timestamp(datetime.datetime(2020,8,12,15,45,55)))
# Timestamp('2020-08-12 15:45:55')


# 指定时间字符串
print(pd.Timestamp('2023-12-25'))
# 2023-12-25 00:00:00
print(pd.Timestamp('2025-09-22'))
# 2025-09-22 00:00:00
# 指定时间位置数字，可依次定义year、month、day、hour、minute、second、microsecond：
pd.Timestamp(2012, 5, 1)
# Timestamp('2012-05-01 00:00:00')
pd.Timestamp(2017, 1, 1, 12)
# Timestamp('2017-01-01 12:00:00')
pd.Timestamp(year=2017, month=1, day=1, hour=12)
# Timestamp('2017-01-01 12:00:00')

# 解析时间戳：
print(pd.Timestamp(19999999999,unit='s'))
# 2603-10-11 11:33:19
print(pd.Timestamp(dt.datetime.now()))

# 用tz指定时区，需要记住的是北京时间值为Asia/Shanghai

pd.Timestamp(1513393355, unit='s', tz='US/Pacific')
# Timestamp('2017-12-15 19:02:35-0800', tz='US/Pacific')
# 指定为北京时间
pd.Timestamp(1513393355, unit='s', tz='Asia/Shanghai')
# Timestamp('2017-12-16 11:02:35+0800', tz='Asia/Shanghai')

# 获取到当前时间，从而可通过属性取到今天的日期、年份等信息：
print(pd.Timestamp('today'))
print(pd.Timestamp('now'))
# Timestamp('2023-10-23 15:31:55.400838')
print(pd.Timestamp('today').date()) # 只取日期

# note: 通过当前时间计算出昨天、明天等信息：
yesteday = pd.Timestamp('now')-pd.Timedelta(days=1) #
print(pd.Timedelta(days=1))
print(yesteday)

tomorrow = pd.Timestamp('now')+pd.Timedelta(days=1)
print(tomorrow)

# note: 当月月初

starof_month = pd.Timestamp('now').replace(day =1)
print(starof_month)
import time
# 时间的属性
time.asm8 # 返回NumPy datetime64格式（以纳秒为单位）
# numpy.datetime64('2020-06-09T16:30:54.813664000')
time.dayofweek # 1（周几，周一为0）
time.dayofyear # 161（一年的第几天）
time.days_in_month # 30（当月有多少天）
time.daysinmonth # 30（同上）
time.freqstr # None（周期字符）
time.is_leap_year # True（是否闰年，公历的）
time.is_month_end # False（是否当月最后一天）
time.is_month_start # False（是否当月第一天）
time.is_quarter_end # False（是否当季最后一天）
time.is_quarter_start # False（是否当季第一天）
time.is_year_end # 是否当年最后一天
time.is_year_start # 是否当年第一天
time.quarter # 2（当前季度数）
# 如指定，会返回类似<DstTzInfo 'Asia/Shanghai' CST+8:00:00 STD>
time.tz # None（当前时区别名）
time.week # 24（当年第几周）
time.weekofyear # 24（同上）
time.day # 9（日）
time.fold # 0
time.freq # None（频度周期）
time.hour # 16
time.microsecond # 890462
time.minute # 46
time.month # 6
time.nanosecond # 0
time.second # 59
time.tzinfo # None
time.value # 1591721219890462000
time.year # 2020

# 时间相关方法
time = pd.Timestamp('now', tz='Asia/Shanghai')
# Timestamp('2020-06-09 16:55:58.027896+0800', tz='Asia/Shanghai')

# 转换为指定时区
time.astimezone('UTC')
# Timestamp('2020-06-09 08:55:58.027896+0000', tz='UTC')

# 转换单位，向上舍入
time.ceil('s') # 转为以秒为单位
# Timestamp('2020-06-09 16:55:59+0800', tz='Asia/Shanghai')
time.ceil('ns') # 转为以纳秒为单位
time.ceil('d') # 保留日
time.ceil('h') # 保留时

# 转换单位，向下舍入
time.floor('h') # 保留时
# Timestamp('2020-06-09 17:00:00+0800', tz='Asia/Shanghai')

# 类似四舍五入
time.round('h') # 保留时

# 返回星期名
time.day_name() # 'Tuesday'
# 月份名称
time.month_name() # 'June'

# 将时间戳规范化为午夜，保留tz信息
time.normalize()
# Timestamp('2020-06-09 00:00:00+0800', tz='Asia/Shanghai')

# 将时间元素替换datetime.replace，可处理纳秒
time.replace(year=2019) # 年份换为2019年
# Timestamp('2019-06-09 17:14:44.126817+0800', tz='Asia/Shanghai')
time.replace(month=8) # 月份换为8月
# Timestamp('2020-08-09 17:14:44.126817+0800', tz='Asia/Shanghai')

# 转换为周期类型，将丢失时区
time.to_period(freq='h') # 周期为小时
# Period('2020-06-09 17:00', 'H')

# 转换为指定时区
time.tz_convert('UTC') # 转为UTC时间
# Timestamp('2020-06-09 09:14:44.126817+0000', tz='UTC')

# 本地化时区转换
time = pd.Timestamp('now')
time.tz_localize('Asia/Shanghai')
# Timestamp('2020-06-09 17:32:47.388726+0800', tz='Asia/Shanghai')
time.tz_localize(None) # 删除时区

# 对于时间的缺失值，有专门的NaT来表示：
pd.Timestamp(pd.NaT)
# NaT

pd.Timedelta(pd.NaT)
# NaT

pd.Period(pd.NaT)
# NaT

# 类似np.nan
pd.NaT == pd.NaT
# False
# NaT可以代表固定时间、时长、时间周期为空的情况，类似于np.nan可以参与到时间的各种计算中：
pd.NaT + pd.Timestamp('20201001')
# NaT

pd.NaT + pd.Timedelta('2 days')
# NaT

pd.Timedelta('2 days') - pd.NaT
# NaT

names = ['group_a', 'group_b', 'group_c']
values = [1, 10, 100]

