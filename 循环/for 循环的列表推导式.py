'''
语法:
[expression for item in iterable if condition]
其中：

expression：表示要对迭代器中的每个元素执行的操作，也就是最终要生成的列表元素。
item：表示从可迭代对象中取出的一个元素。
iterable：表示可迭代对象，如列表、元组或字符串。
condition：可选参数，表示对元素进行筛选的条件，只有满足条件的元素才会被添加到列表中。

'''

# 举个例子，假设我们要生成一个列表，其中包含1到10之间所有偶数的平方，可以使用以下代码：
even_squares = [i ** 2  # 对元素要执行的操作
                for i in range(1, 11)  # 构建 for 循环
                if i % 2 == 0]
print(even_squares)

#  列表推导式的嵌套
test = [a + b + c for a in 'abc' for b in 'def' for c in 'hij']
print(test)
