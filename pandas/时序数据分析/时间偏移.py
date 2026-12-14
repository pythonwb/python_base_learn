import pandas as pd
import numpy as np




# 时间偏移
# DateOffset对象
'''
与时长Timedelta不同，时间偏移DateOffset不是数学意义上的增加或减少，而是根据实际生活的日历对现有时间进行偏移
'''
from pandas.tseries.offsets import DateOffset
ts = pd.Timestamp('2020-01-01 09:10:11')

# 向未来偏移三个月
ts + DateOffset(months=3)
# Timestamp('2020-04-01 09:10:11')
# 向过去偏移三个月
print(ts-DateOffset(months=3))
# 2019-10-01 09:10:11

print(ts)
# 偏移一年
print(ts+DateOffset(year=1)) # 0001-01-01 09:10:11

# 更安全的做法
from dateutil.relativedelta import relativedelta
result = ts + relativedelta(years=1)
print(result)




ts + DateOffset(hours=2)
# Timestamp('2020-01-01 11:10:11')
ts + DateOffset()
# Timestamp('2020-01-02 09:10:11')

# 偏移一个月
result1 = ts + relativedelta(months=1)
print(result1)

# 锚定偏移
# 对于固定在特定频率开始或结束（MonthEnd、MonthBegin、WeekEnd等）的偏移，向前和向后移动的规则是：当n不为0时，如果给定日期不在锚点上，则它会捕捉到下一个（上一个）锚点，并向前或向后移动|n|–1步。
pd.Timestamp('2020-01-02') + pd.offsets.MonthBegin(n=1)
# Timestamp('2020-02-01 00:00:00')

pd.Timestamp('2020-01-02') + pd.offsets.MonthEnd(n=1)
# Timestamp('2020-01-31 00:00:00')

pd.Timestamp('2020-01-02') - pd.offsets.MonthBegin(n=1)
#  Timestamp('2020-01-01 00:00:00')

pd.Timestamp('2020-01-02') - pd.offsets.MonthEnd(n=1)
# Timestamp('2013-12-31 00:00:00')

pd.Timestamp('2020-01-02') + pd.offsets.MonthBegin(n=4)
# Timestamp('2020-05-01 00:00:00')

pd.Timestamp('2020-01-02') - pd.offsets.MonthBegin(n=4)
# Timestamp('2013-10-01 00:00:00')

# 如果给定的日期在锚点上，则将其前移或后移|n|步：
pd.Timestamp('2020-01-01') + pd.offsets.MonthBegin(n=1)
# Timestamp('2020-02-01 00:00:00')

pd.Timestamp('2020-01-31') + pd.offsets.MonthEnd(n=1)
# Timestamp('2020-02-28 00:00:00')

pd.Timestamp('2020-01-01') - pd.offsets.MonthBegin(n=1)
# Timestamp('2019-12-01 00:00:00')

pd.Timestamp('2020-01-31') - pd.offsets.MonthEnd(n=1)
# Timestamp('2019-12-31 00:00:00')

pd.Timestamp('2020-01-01') + pd.offsets.MonthBegin(n=4)
# Timestamp('2020-05-01 00:00:00')

pd.Timestamp('2020-01-31') - pd.offsets.MonthBegin(n=4)
# Timestamp('2019-10-01 00:00:00')

# 对于n=0的情况，如果在锚点上，则日期不会移动，否则它将前移动到下一个锚点

pd.Timestamp('2020-01-02') + pd.offsets.MonthBegin(n=0)
# Timestamp('2020-02-01 00:00:00')

pd.Timestamp('2020-01-02') + pd.offsets.MonthEnd(n=0)
# Timestamp('2020-01-31 00:00:00')

pd.Timestamp('2020-01-01') + pd.offsets.MonthBegin(n=0)
# Timestamp('2020-01-01 00:00:00')

pd.Timestamp('2020-01-31') + pd.offsets.MonthEnd(n=0)
# Timestamp('2020-01-31 00:00:00')
# 自定义工作时间
import datetime

weekmask_egypt = 'Sun Mon Tue Wed Thu'

# 定义出五一劳动节的日期，因为放假
holidays = ['2018-05-01',
            datetime.datetime(2019, 5, 1),
            np.datetime64('2020-05-01')]

# 自定义工作日中传入休假日期，一个正常星期工作日的顺序
bday_egypt = pd.offsets.CustomBusinessDay(holidays=holidays,
                                          weekmask=weekmask_egypt)

# 指定一个日期
dt = datetime.datetime(2020, 4, 30)
# 偏移两个工作日，跳过了休假日
dt + 2 * bday_egypt
# Timestamp('2020-05-04 00:00:00')

# 我们输出星期对照观察一下，发现跳过了2020年5月1日（定义的休假日）和2020年5月2日（定义的工作周中为休息日）：
# 输出时序及星期几
idx = pd.date_range(dt, periods=5, freq=bday_egypt)
pd.Series(idx.weekday+1, index=idx)
'''
2020-04-30    4
2020-05-03    7
2020-05-04    1
2020-05-05    2
2020-05-06    3
Freq: C, dtype: int64
'''
# BusinessHour表是开始和结束工作的小时时间，默认的工作时间是9:00—17:00，与时间相加超过一个小时会移到下一个小时，超过一天会移动到下一个工作日。
bh = pd.offsets.BusinessHour()
bh
# <BusinessHour: BH=09:00-17:00>

# 2020-08-01是周五
pd.Timestamp('2020-08-01 10:00').weekday()
# 4

# 增加一个工作小时
pd.Timestamp('2020-08-01 10:00') + bh
# Timestamp('2020-08-01 11:00:00')

# 一旦计算就等于上班了，等同于pd.Timestamp('2020-08-01 09:00') + bh
pd.Timestamp('2020-08-01 08:00') + bh
# Timestamp('2020-08-01 10:00:00')

# 计算后已经下班了，就移到下一个工作小时（跳过周末）
pd.Timestamp('2020-08-01 16:00') + bh
#  Timestamp('2020-08-04 09:00:00')

# 同上逻辑，移动一个工作小时
pd.Timestamp('2020-08-01 16:30') + bh
#  Timestamp('2020-08-04 09:30:00')

# 偏移两个工作小时
pd.Timestamp('2020-08-01 10:00') + pd.offsets.BusinessHour(2)
# Timestamp('2020-08-01 12:00:00')

# 减去3个工作小时
pd.Timestamp('2020-08-01 10:00') + pd.offsets.BusinessHour(-3)
# Timestamp('2020-07-31 15:00:00')

# 可以自定义开始和结束工作的时间，格式必须是hour:minute字符串，不支持秒、微秒、纳秒
# 11点开始上班
bh = pd.offsets.BusinessHour(start='11:00', end=datetime.time(20, 0))
bh
# <BusinessHour: BH=11:00-20:00>

pd.Timestamp('2020-08-01 13:00') + bh
# Timestamp('2020-08-01 14:00:00')

pd.Timestamp('2020-08-01 09:00') + bh
# Timestamp('2020-08-01 12:00:00')

pd.Timestamp('2020-08-01 18:00') + bh
# Timestamp('2020-08-01 19:00:00')
# start时间晚于end时间表示夜班工作时间。此时，工作时间将从午夜延至第二天
bh = pd.offsets.BusinessHour(start='17:00', end='09:00')
bh
# <BusinessHour: BH=17:00-09:00>

pd.Timestamp('2014-08-01 17:00') + bh
# Timestamp('2014-08-01 18:00:00')

pd.Timestamp('2014-08-01 23:00') + bh
# Timestamp('2014-08-02 00:00:00')

# 尽管2014年8月2日是周六，
# 但因为工作时间从周五开始，因此也有效
pd.Timestamp('2014-08-02 04:00') + bh
# Timestamp('2014-08-02 05:00:00')

# 虽然2014年8月4日是周一，
# 但开始时间是周日，超出了工作时间
pd.Timestamp('2014-08-04 04:00') + bh
# Timestamp('2014-08-04 18:00:00')