from datetime import datetime
from datetime import timedelta

# NOTE 时间运算

# 创建两个datetime类型的对象
delta1 = datetime(2028, 8, 15) - datetime(2028, 8, 7)  # 相差时间

print('delta1的数据类型是:', type(delta1), delta1)  # delta1的数据类型是: <class 'datetime.timedelta'> 8 days, 0:00:00
print('间隔天数为',delta1.days)
# 加上一段时间
cal_datetime = datetime(2028, 8, 1) + delta1  # 1号加上8天
print(cal_datetime)  # 2028-08-09 00:00:00

# 通过传入参数的方式创建时间日期对象
td1 = timedelta(days=10)
print(type(td1), td1)  # <class 'datetime.timedelta'> 10 days, 0:00:00
cal_datetime2 = datetime(2028, 8, 1) + td1
print(cal_datetime2)  # 2028-08-11 00:00:00

