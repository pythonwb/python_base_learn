import time
'''
函数名称            功能描述
time()          获取当前时间戳          
localtime(sec)  获取指定时间戳对应的本地时间的struct time对象
ctime()         获取获取当前时间戳对应的易读字符串
strftime()      格式化时间,结果为字符串
strptime()      提取字符串的时间，结果为struct time对象
sleep(sec)      休眠sec秒
'''

# 获取当前时间戳
now = time.time()
print(now)  # 1704272453.3784404

# 将时间戳转化为本地时间
timestamp = 1626858000  # 2021-07-21 12:00:00 的时间戳
local_time = time.localtime(timestamp)
print("指定时间戳对应的本地时间为:", local_time) # time.struct_time(tm_year=2021, tm_mon=7, tm_mday=21, tm_hour=17, tm_min=0, tm_sec=0, tm_wday=2, tm_yday=202, tm_isdst=0)


# 获取指定时间戳对应的本地时间的struct_time对象
obj = time.localtime()
print(obj)  # time.struct_time对象 (tm_year=2024, tm_mon=1, tm_mday=3, tm_hour=17, tm_min=1, tm_sec=48, tm_wday=2, tm_yday=3, tm_isdst=0)

# 提取当前对象的年份月份
print(obj.tm_year,'年',obj.tm_mon,'月')      # 2024 年 1 月


# 获取获取当前时间戳对应的易读字符串
ct= time.ctime()
print(ct)       # Wed Jan  3 17:05:24 2024
# 格式化时间,结果为字符串
str_time = time.strftime('%Y-%m-%d',time.localtime())
str_time2 = time.strftime('%Y-%m-%d-%H:%M:%S',time.localtime())
print(str_time) # 2024-01-03
print(str_time2)    # 2024-01-03-17:14:21

# 字符串转为 struct_time
print(time.strptime('2024-08-06','%Y-%m-%d')) # time.struct_time(tm_year=2024, tm_mon=8, tm_mday=6, tm_hour=0, tm_min=0, tm_sec=0, tm_wday=1, tm_yday=219, tm_isdst=-1)


# 程序暂停
time.sleep(20)
print('hello world')
