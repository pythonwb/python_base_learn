'''
读写方法
文件的基本操作                     描述说明

file.read(size)                 从文件中读取size个字符或字节，如果没有给定参数，则读取文件中的全部内容
file.readline(size)             读取文件中的一行数据，如果给定参数，则为读取这一行中的size个字符或字节
file.readlines()                从文件中读取所有内容，结果为列表类型
file.write(s)                   将字符串s写入文件
file.writelines(lst)            将内容全部为字符串的列表Ist写入文件
file.seek(offset)               改变当前文件操作指针的位置,英文占一个字节，中文gbk编码占两个字节，utf-8编码占三个字节
测试
'''


"""
演示文件读取的常用操作
"""

import time
import os

# 打开文件

f = open("将进酒.txt", mode='r', encoding="UTF-8")
print(f)
print(type(f))

# 读取文件
# print(f"读取11个字符的长度内容是:{f.read(11)}")
# print(f"read方法读取全部内容的结果是：{f.read()}")  # 读取位置的指针从上一个读取结束的位置开始

print("*" * 50)

# 读取文件 readlines 方法
# lines = f.readlines()
# print(f"lines的类型是{type(lines)}")
# print(f"lines的类容是:{lines}")  # 读取全部的行并分割为列表

# 按照行读取数据 readline
# line1 = f.readline()
# line2 = f.readline()
# line3 = f.readline()
# print(f"第一行数据是：{line1}")
# print(f"第二行数据是：{line2}")
# print(f"第三行数据是：{line3}")

# for 循环读取文件行
for lin in f:
    print(f"f每一行的数据是:{lin}")
# f.close 文件的关闭
f.close()
# with open 语法操作文件,不需要写f.close就能自动关闭保存文件
with open("将进酒.txt", "r", encoding="UTF-8") as f:
    for line in f:
        print(f"每一行数据是：{line}")

time.sleep(500000)


