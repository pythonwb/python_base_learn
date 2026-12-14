'''
函数名称            描述说明
getcwd()            获取当前的工作路径
listdir(path)       获取path路径下的文件和目录信息，如果没有指定path则获取当前路径下的文件和目录信息
mkdir(path)         在指定路径下创建目录 (文件夹)
makedirs(path)      创建多级目录

函数名称            描述说明
rmdir(path)         删除path下的空目录
removedirs(path)    删除多级目录
chdir(path)             把path设置为当前目录
walk(path)          遍历目录树，结果为元组，包含所有路径名、所有目录列表和文件列表
remove(path)        删除path指定的文件
rename(old,new)      将old重命名为new
stat(path)          获取path指定的文件信息
startfile(path)     启动path指定的文件
'''
import os

# 获取当前的工作路径

print(f'当前的工作路径为:{os.getcwd()}')  # 当前的工作路径为:C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块

# note 获取当前路径下的目录以及文件,返回一个列表
lst = os.listdir()
# note 可以指定路径
lst2 = os.listdir(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件')
print(lst2)
# ['SQL每日库存.xlsx', '业绩表.xlsx', '判断后新增列案例数据.xlsx']

# 创建新的文件夹
# os.makedirs('测试')

# note 创建多层级文件夹
# os.makedirs('.//aa//bb//cc')

# 删除目录
# os.rmdir('./测试')
# 删除层级多个目录
# os.removedirs('./aa//bb//cc')

# 改变当前的工作路径,后续的代码便会在新的工作目录下面进行
# os.chdir(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化')
print(os.getcwd())  # 新的工作目录:C:\Users\USER\OneDrive\py_learn\pythonProject1\Excel自动化

# note 遍历目录树,输出所有的文件夹和子文件夹的数据,相当于递归操作
for dirs, dirlst, filelst in os.walk(r'C:\Users\USER\OneDrive\py_learn\pythonProject1'):
    print(dirs)
    print(dirlst)
    print(filelst)
    print("-" * 10)

# note 删除文件
# os.remove('./a.txt')

# 重命名文件
# os.renames('./空白.txt','./李不白.txt')

# 获取文件路径
print(os.path.abspath('./李不白.txt'))  # C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块\李不白.txt

# 获取文件信息
# 创建一个函数将时间戳转为时间日期

import time


def timestamp_to_date(timestamp):
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(timestamp))


info = os.stat('./李不白.txt')

print(info) # os.stat_result(st_mode=33206, st_ino=8725724278735117, st_dev=3125584526, st_nlink=1, st_uid=0, st_gid=0, st_size=0, st_atime=1704357627, st_mtime=1704357627, st_ctime=1704357627)

# 获取最近一次访问时间
print(timestamp_to_date(info.st_atime)) # 2024-01-04 16:40:27

# 获取最近一次修改时间
print(timestamp_to_date(info.st_mtime)) # 2024-01-04 16:40:27

# 获取文件的大小
print(info.st_size) # 68个字节

# note  启动路径下的文件,只需要给出对应文件所在的路径即可
os.startfile('Out_5.csv')

# 启动qq
os.startfile("D:\QQ\Bin\QQScLauncher.exe")
