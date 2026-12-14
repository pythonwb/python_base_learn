"""
演示文件的写入
"""

# 打开文件，不存在的文件, r, w, a
import time

f = open("D:/test.txt", "w", encoding="UTF-8")  # 以"W"形式读取文如果文件不存在就创建
f.write("HELLO WORLD")

# flush 刷新写入硬盘

f.flush()  # 将内存中积攒的内容，写入到硬盘的文件中

# f.close()                       # close方法，内置了flush的功能的
# 打开一个存在的文件
f = open("D:/test.txt", "w", encoding="UTF-8")
# write写入、flush刷新
f.write("黑马程序员")
# close关闭
f.close()
