'''
类名                              功能描述
datetime.datetime                表示日期时间的类
datetime.timedelta              表示时间间隔的类
datetime.date                   表示日期的类
datetime.time                   表示时间的类
datetime.tzinfo                 时区相关的类

'''
# 从datetime 模块中导入datetime 类
from datetime import datetime

# note 获取当前的日期时间
dt = datetime.now()
print(dt.month)
print(dt)  # 2024-01-03 17:52:11.456020

# datetime 是一个类 可以创建一个实例化的对象
dt2 = datetime(2024, 8, 8, 20, 8, 8, 8)
print(f"df2的数据类型是{type(dt2)},dt2:{dt2}")  # df2的数据类型是<class 'datetime.datetime'>,dt2:2024-08-08 20:08:08.000008d
# 取出其年月日
print(f"{dt2.year}年-{dt2.month}月-{dt2.day}日")  # 2024年-8月-8日

# 比较两个datetime 类型对象的大小
print(dt > dt2)  # False
print(dt < dt2)  # True

# datetime 类型与字符串进行转换
now_dt = datetime.now()
print(now_dt)       # 2024-01-31 10:21:26.431046
print(now_dt.date()) # 2024-01-31

now_dt_srt = now_dt.strftime('%Y-%m-%d')
print(type(now_dt_srt), now_dt_srt)  # <class 'str'> 2024-01-03

# 字符串类型转为datetime 类型
str_datetime = '2023年9月9日 21点9分9秒'
dt3 = datetime.strptime(str_datetime, '%Y年%m月%d日 %H点%M分%S秒')
print(dt3)  # 2023-09-09 21:09:09
