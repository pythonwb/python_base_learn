"""
Python 列表推导式是什么
列表推导式是 Python 语言特有的一种语法结构，也可以看成是 Python 中一种独特的数据处理方式，
它在 Python 中用于 转换 和 过滤 数据。

其语法格式如下所示，其中 [if 条件表达式] 可省略。

[表达式 for 迭代变量 in 可迭代对象 [if 条件表达式]]

"""
import numpy as np

# for 循环写法
ne_list = []
for i in range(1, 10):
    ne_list.append(i ** 2)

print(ne_list)
# 列表推导式形式的写法
list1 = [i ** 2 for i in range(1, 10)]
print(list1)

# 将if语句嵌入for循环
list2 = [i ** 2 for i in range(1, 10) if i % 2 == 0]  # 是偶数就平方
print(list2)
list3 = [i ** 2 if i % 2 == 0 else i + 1 for i in range(1, 10)]  # 是偶数就平方,是奇数就加一
print(list3)

# 优化两层for循环
# 以元组的方式传递参数,返回由元组构成的列表
new_list = [(x, y) for x in range(1, 3) for y in range(4, 8)]
print(new_list) # [(1, 4), (1, 5), (1, 6), (1, 7), (2, 4), (2, 5), (2, 6), (2, 7)]

new_list = [(x + 1, y * 2) for x in range(1, 3) for y in range(4, 8)]
print(new_list)

# 可以无上限的嵌套
nn_list = [(x, y, z, m) for x in range(3) for y in range(3) for z in range(3) for m in range(3)]
print(nn_list)

# 当然在多层列表推导式里面，依旧支持 if 语句，并且 if 后面可以用前面所有迭代产生的变量，
# 不过不建议超过 2 成，超过之后会大幅度降低你代码的可阅读性。
nn_list = [(x, y, z, m) for x in range(3) if x > 1 for y in range(3) if y > 1 for z in range(3) for m in range(3)]
print(nn_list)
nn_list = [(x, y, z, m) for x in range(3) for y in range(3) for z in range(3) for m in range(3) if x > 1 and y > 1]
print(nn_list)
nn_list = [(x, y, z, m) for x in range(3) for y in range(3) for z in range(3) for m in range(3) if x > 1 if y > 1]
print(nn_list)
# 在 Python3 中列表推导式具备局部作用域，表达式内部的变量和赋值只在局部起作用，
# 表达式的上下文里的同名变量还可以被正常引用，局部变量并不会影响到它们。所以其不会有变量泄漏的问题。例如下述代码：
x = 6
my_var = [x * 2 for x in range(3)]
print(my_var)
print(x)  # 依然等于6

# 列表推导式的嵌套

var_test = [x + 100 for x in [i + 8 for i in range(1, 3)]]
print(var_test)
my_list = [1, 2, 3]
new_list = [item * 2 for item in my_list]
print(new_list)

print("-"*50)

test_list1 = [[1,2,3],['a','b','c'],[7,8,9]]
test_list2 = []
for j in test_list1:
    for i in j:
        test_list2.append(i)
print(test_list2)
# 使用列表推导式的嵌套
temp_list3 = [ i for j in test_list1 for i in j]
print(temp_list3)  #与temp_list2 结果一致


test_list4 = [[1,2,3],[4,5,6],[7,8,9]]
temp_list5 = [ i for j in test_list4 for i in j if i % 2 ==0]
print(temp_list5)


# temp_list1 = (np.arange(0,24).reshape(2,4,3))
# print(temp_list1)
# temp_list2 = [i for j in temp_list1 for i in j]
