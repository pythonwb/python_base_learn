"""
演示以数据容器的角色，学习字符串的相关操作
"""

my_str = "大鹏一日同风起，扶摇直上九万里。\n假令风歇时下来，犹能簸却沧溟水。\n世人见我恒殊调，闻余大言皆冷笑。\n宣父犹能畏后生，丈夫未可轻年少。"
print(my_str, '-' * 15)
# 通过下标索引取值
value = my_str[1]
value2 = my_str[-8]
value3 = my_str[0:8]
print(f"从字符串取下标为2的元素值是：{value},取下标为-8的元素。值是：{value2}")
print(value3)

# index方法
value = my_str.index('大鹏')
value2 = my_str.index('扶摇')
print(f"该字符串下查找'大鹏'的索引位置为{value}\n 该字符串下查找'扶摇'的索引位置为{value2}")
# 可以发现对应组合型的字符串,以该组合字符串的首个字符串出现的位置为索引

# replace 方法
# 将大鹏替换为麻雀
my_str = my_str.replace('大鹏', '麻雀')
print(my_str)

# split方法,将字符串分割为列表
print(my_str.split("，"))

# strip方法
my_str = " hello world   "
new_my_str = my_str.strip()  # 不传入参数，去除首尾空格
print(f"分割之前{my_str},长度为{len(my_str)},分割之后{new_my_str},长度为:{len(new_my_str)}")

# strip 传入参数的用法
my_str = "12itheima and itcast21"
new_my_str = my_str.strip("12")  # 只要头尾包含有指定字符序列中的字符就删除：
print(f"字符串{my_str}被strip('12')后，结果：{new_my_str}")

# 统计字符串中某字符串的出现次数, count
my_str = '鹅鹅鹅曲项向天歌'
print(my_str.count('鹅'))  # 统计'鹅'出现的次数

#  统计字符串的长度 len()
print(len(my_str))

# 描述
# Python join() 方法用于将序列中的元素以指定的字符连接生成一个新的字符串。
#
# 语法
# join()方法语法：
#
# str.join(sequence)
# 参数
# sequence -- 要连接的元素序列。
# 返回值
# 返回通过指定字符连接序列中元素后生成的新字符串

s1 = "-"
s2 = ""
seq = ("r", "u", "n", "o", "o", "b")  # 字符串序列
print(s1.join(seq))
print(s2.join(seq))

# 查询是否包含某个字符串的几种常用方法
# contain 方法
# find 方法
# endswith
# firstwith 方法
# isin
l = ['a', 'b', 'c']
str_join = "".join(l)
print(str_join)
s = 'AsGGjK'
s2 = "".join([str.upper(row) if index == 0 else str.lower(row) for index, row in enumerate(s)])
print(s2)
