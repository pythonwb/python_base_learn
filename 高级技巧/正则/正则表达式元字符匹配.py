"""
演示Python正则表达式使用元字符进行匹配
"""
import re

s = "itheima1 @@python2 !!666 ##itccast3"
# 找出全部数字
result = re.findall(r"[0-9]", s)
print(result)  # 输出 ['1', '2', '6', '6', '6', '3']

# 找出指定范围的数字(找出5-9的数字)
result = re.findall(r"[5-9]", s)
print(result)  # 输出['6', '6', '6']

# 找出特殊字符
result = re.findall(r"\W", s)
print(result)  # 输出 [' ', '@', '@', ' ', '!', '!', ' ', '#', '#']

# 找出b-e,F-G的字母
result = re.findall(r"[b-e,F-G]", s)
print(result)  # 输出 ['e', 'c', 'c']

# 找出全部英文字母
result = re.findall(r"[a-z,A-Z]", s)  # [a-z]表示小写,[A-Z]表示大写
print(result)  # 输出 ['i', 't', 'h', 'e', 'i', 'm', 'a', 'p', 'y', 't', 'h', 'o', 'n', 'i', 't', 'c', 'c', 'a', 's', 't']

# 匹配账号，只能由字母和数字组成，长度限制6到10位

s = '123456_'
result = re.findall(r"\d{6,10}", s)
print(result)
# 匹配QQ号，要求纯数字，长度5-11，第一位不为0
s = '100000000'
# result = re.findall(r"^[1-9]\d{5,11}",s) # ^[1-9]表示开头不为0,
result = re.findall(r"^[1-9][0-9]{5,11}", s)
print(result)
# 匹配邮箱地址，只允许qq、163、gmail这三种邮箱地址
s1 = 'user@qq.com'
s2 = 'demo@example.com'
s3 = 'sample@gmail.com'

pattern = r"(^[\w-]+(\.[\w-])*@(qq|163|gmail)(\.[\w-]+)+$)"  # 外面加一个括号变为一个整体
print(re.findall(pattern, s1))
print(re.findall(pattern, s2))
print(re.findall(pattern, s3))
# 如果只想要第一个
print(re.match(pattern, s1))
print(re.match(pattern, s2))
print(re.match(pattern, s3))

s = '0000A2265'
print(re.findall('[A-Z]\d+', s))
