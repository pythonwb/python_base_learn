# 定义一个列表
my_list = ['悦颜防晒', '沁爽防晒', '水感防晒', '轻薄倍护防晒', '清透物理防晒']
print(my_list)
#  列表的索引,通过下标索引取出所需数据
print(my_list[0])
print(my_list[0:3])
print(my_list[0:4: 2])  # 步长为2
print(my_list[-1])
# 获取元素值的索引位置
print(my_list.index('沁爽防晒'))  # 1
# 增删改查-增加元素
# 使用 insert 在指定位置处插入元素
my_list.insert(3, '高倍物理防晒')  # 在 索引为3 的位置插入元素
print(my_list)

# append 形式的追加只能在尾部进行追加
my_list.append('橙色小胖')  # 增加一个新的元素,"橙色小胖"
print(my_list)

# 一次性增加多个元素
# 增加一个新的列表元素
# 使用 append insert 只能直接加入新的 一个完整的列表
# insert_list = ['小绿瓶抗油防晒','小紫瓶抗氧化防晒','小黄瓶抗敏感防晒']
# my_list.insert(2,insert_list)
# print(my_list)
# my_list.append(insert_list)
# print(my_list)
# 使用 "+" 号批量增加元素
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list1 + list2)  # 列表相加

# 使用expend 批量增加元素
expend_list = ['小绿瓶抗油防晒', '小紫瓶抗氧化防晒', '小黄瓶抗敏感防晒']
my_list.extend(expend_list)
print(my_list)

# 删除元素
# 方式1：pop 列表[下标]
my_list.pop(1)
print(my_list)  # 沁爽防晒被删除了

# 方式2 : del 列表[下标]
del my_list[2]  # 高倍防晒被删除了
print(my_list)

# 方式3 remove
for i in ['橙色小胖', '小绿瓶抗油防晒', '小紫瓶抗氧化防晒']:
    my_list.remove(i)
print(my_list)
# 注意:remove操作只会移除第一个匹配到的值
test_lst = ['a', 'a', 'b', 'c']
test_lst.remove('a') # 返回 ['a', 'b', 'c'],而不是把'a'全部移除
print(test_lst)
# 修改元素
# 将第二个 位置的元素修改为'火辣防晒'
my_list[1] = '火辣防晒'
print(my_list)

# 列表的拼接
list_join = "-".join(my_list)
print(list_join)

# 列表的排序
"""
list.sort()是一种原地操作并不会返回新的列表
sort()的语法为：
sort()有两个可选参数key和reverse。key代表键函数，对每个列表项应用函数（如key=str.lower），以便根据它们的返回值进行排序。
传入的是一个可调用对象，首个参数是列表的每个元素，返回的是此函数处理后的值。
reverse是一个布尔值，用来设置排序方式，默认为升序，设置为True时为降序
"""

a = [3, 1, 2, 1, 5, 6, 7, 4]
print(a.sort())  # None 原地操作并不会返回新的结果

# 若想要实现非原地操作使用sorted
b = sorted(a)
print(b)  # [1, 1, 2, 3, 4, 5, 6, 7]

# 列表元素互换位置
# 1.使用临时变量交换位置：
my_list = [1, 2, 3, 4]
# 交换第一个和第三个元素的位置
temp = my_list[0]
my_list[0] = my_list[2]
my_list[2] = temp
print(my_list)  # 输出 [3, 2, 1, 4]
# 2.使用多重赋值交换位置
my_list = [1, 2, 3, 4]
# 交换第一个和第三个元素的位置
my_list[0], my_list[2] = my_list[2], my_list[0]
print(my_list)  # 输出 [3, 2, 1, 4]

# 使用列表切片交换位置：
my_list = [1, 2, 3, 4]
# 交换第一个和第三个元素的位置
my_list[0:3] = [my_list[2], my_list[1], my_list[0]]
print(my_list)  # 输出 [3, 2, 1, 4]
