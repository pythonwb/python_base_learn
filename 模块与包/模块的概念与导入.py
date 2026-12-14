"""
语法格式: [from 模块名 ] import [模块 | 类 | 变量 | 函数| *] as 别名
"""

# 使用python导入time模块使用 sleep 功能
# import time
# print("你好")
# time.sleep(5)
# print("我好")

# 只导入 time 模块的 sleep 功能
# from time import sleep
# sleep(8)
# print("沉睡8秒")

#  note 使用 * 表示导入 time 模块的所有功能
from time import *
sleep(7)

# 使用 as 给特定供暖加上 别名
import numpy包 as np
import pandas as np
