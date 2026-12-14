import numpy as np
'''
在NumPy中，shape属性是用来获取数组的形状（维度）的。对于一个多维数组，shape属性是一个元组，其中每个元素表示数组在对应维度上的大小。

在你的代码中，t2是一个三维数组，形状为(2, 2, 6)，表示它有3个维度，分别是2、2和6。因此，shape[0]表示数组在第一个维度上的大小，即2
'''
# 数组的构建
t1 = np.array(range(1, 25))
t2 = t1.reshape(2, 2, 6)
print(t1)
print(t2)
print(t2.shape[0])
print("-" * 50)

print(t2.shape[1])

print("-" * 50)

print(t2.shape[2])
# 数组的计算一级广播机制
t3 = np.arange(1, 28).reshape(3, 3, 3)
t5 = np.arange(1, 19).reshape(3, 3, 2)
t4 = np.arange(1, 7).reshape(3, 2)

print(t3)
print("-" * 50)
print(t4)
print("-" * 50)
print(t5)
t6 = t3 + 999  # t3全部会加上999
# t6= t3+t4 # 会报错
t7 = t4 + t5
print("-" * 50)
# print(t6)
print(t7)
