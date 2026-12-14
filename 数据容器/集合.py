"""
集合（set）是一个无序的不重复元素序列。

可以使用大括号 { } 或者 set() 函数创建集合，注意：创建一个空集合必须用 set() 而不是 { }，因为 { } 是用来创建一个空字典。
"""

# 定义集合
my_set = {'悦颜防晒', '沁爽防晒', '倍护防晒', '水感防晒'}
print(f"my_set的类型是{type(my_set)},类容是{my_set}")

# 增删改查

# 增加元素 add 方法
my_set.add('清透物理防晒')
print(my_set)

# 删除元素
my_set.remove('悦颜防晒')
print(f"my_set移除之后的结果是{my_set}")

# discard 方法删除元素,如果元素不存在，不会发生错误
my_set.discard('不存在的防晒')  # 正常运行
my_set.discard('清透物理防晒')
print(f"移除清透物理防晒的结果是{my_set}")
# 随机取出一个元素
element = my_set.pop()  # pop移出的元素是随机的
print(f"取出的元素为{element},取出之后的集合是{my_set}")

# 清空集合
my_set.clear()
print(my_set)

#  集合的 交、差、并

#  集合的交集 intersection()
set1 ={1,2,3,4}
set2 = {1,3,5}
set3 = set1.intersection(set2)
print(f"两个集合的交集结果：{set3}")
print(f"合并后集合1：{set1}")  # 合并后的集合并不会影响原来的集合
print(f"合并后集合2：{set2}")

# 集合的差集
set1.difference(set2)
set3 = set1.difference(set2)
print(f"取出差集后的结果是：{set3}")
print(f"取差集后，原有set1的内容：{set1}")
print(f"取差集后，原有set2的内容：{set2}")

# 消除2个集合的差集
set1 ={1,2,3,4}
set2 = {1,3,5}
set1.difference_update(set2)
print(f"消除差集后，集合1结果：{set1}")
print(f"消除差集后，集合2结果：{set2}")

# 集合的并集
set1 ={1,2,3,4}
set2 = {1,3,5}
set3 = set1.union(set2)
print(f"两个集合的合并结果：{set3}")
print(f"合并后集合1：{set1}")  # 合并后的集合并不会影响原来的集合
print(f"合并后集合2：{set2}")


# 统计集合元素数量len()
set1 = {1, 2, 3, 4, 5, 1, 2, 3, 4, 5}
num = len(set1)
print(f"集合内的元素数量有：{num}个")


# 集合的遍历
# 集合不支持下标索引，不能用while循环
# 可以用for循环
set1 = {1, 2, 3, 4, 5}
for element in set1:
    print(f"集合的元素有：{element}")


# 集合是否相等

# 在Python中，集合（set）是无序的、不重复的元素集合。因为集合是无序的，所以集合中元素的位置不同不会影响集合的相等性
set1 = {1, 2, 3}
set2 = {3, 2, 1}
set3 = {2, 3, 4}

print(set1 == set2)  # 输出: True，因为集合set1和set2包含相同的元素
print(set1 == set3)  # 输出: False，因为集合set1和set3的元素不完全相同

