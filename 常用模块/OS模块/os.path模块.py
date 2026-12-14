import os.path

'''
函数名称                描述说明
abspath(path)           获取目录或文件的绝对路径
exists(path)            判断目录或文件在磁盘上是否存在，结果为bool类型，如果目录或文件在磁盘上存在，结果为True，否则为False
join(path,name)         将目录与目录名或文件名进行拼接，相当于字符串的 “+”操作
splitext()               分别获取文件名和后缀名

basename(path)          从path中提取文件名
dirname(path)           从path中提取路径(不包含文件名
isdir(path)             判断文件夹path是否是有效路径
isfile(path)            判断path是否是有效文件

'''

# 获取目录或文件的绝对路径
# 获取当前目录的绝对路径
print(os.path.abspath('.'))  # C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块
# 获取文件李不白的绝对路径
print(os.path.abspath('./李不白.txt'))  # C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块\李不白.txt
# 判断文件是否存在
print(os.path.exists('./李不白.txt'))  # 相对路径下的: True
print(os.path.exists('./李白.txt'))  # False
# note 拼接路径
print('拼接的路径为:', os.path.join(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块', '李不白.txt'))
# 拼接的路径为: C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块\李不白.txt

# 分割文件名和文件的后缀名
print('分割文件的名和文件后缀名:', os.path.splitext('李不白.txt'))  # 分割文件的名和文件后缀名: ('李不白', '.txt')

# 提取文件名
print('提取的文件名为:', os.path.basename('./李不白.txt'))  # 提取的文件名为: 李不白.txt

# 提取路径
print('提取的路径为:%s' % (os.path.dirname(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块\李不白.txt')))
# 提取的路径为:C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块

# 判断一个路径是否有效

print("该路径的有效性为:", os.path.isdir(r'C:\Users\USER\Desktop'))
# 该路径的有效性为: True
print("该路径的有效性为:", os.path.isdir(r'C:\Users\USER\Desktop\不存在的测试路径'))
# 该路径的有效性为: False

# isfile(path)  判断一个文件是否有效
print("该文件的有效性为:", os.path.isfile(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\常用模块\OS模块\李不白.txt')) # True

# NOTE 获取当前用户的桌面路径
desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')

print("当前系统的桌面路径为:", desktop_path)
