"""
正则表达式基础
"""

# 三个基础方法
"""

Python正则表达式，使用re模块，并基于re模块中三个基础方法来做正则匹配。
分别是：match、search、findall 三个基础方法

"""
import re

# re.match(匹配规则， 被匹配字符串)
# 从被匹配字符串开头进行匹配， 匹配成功返回匹配对象（包含匹配的信息），匹配不成功返回空。
# 从头开始匹配 match
s = 'python i like python2 '
result = re.match('python', s)
print(result)  # <re.Match object; span=(0, 6), match='python'>
print(result.span())  # (0, 6)
print(re.match('bin', s))  # 结果返回None 匹配不到

# search(匹配规则， 被匹配字符串)
# 搜索整个字符串，找出匹配的。从前向后，找到第一个后，就停止，不会继续向后
# 搜索匹配

result_search = re.search('python2', s)  # 全局搜索
print(result_search)
print(re.search('Python', s))

# findall 匹配全部
s = 'python222python333python555'
result_find_all = re.findall('python', s)  # 返回所有结果组成的列表
print(result_find_all)
# 找不到返回list[]
print(re.findall('nini', s))  # []

