#  zip对象 与 enumerate方法
# zip() 函数用于可迭代的对象作为参数,将对象中对应元素打包成一个个元组构成的可迭代对象,通过tuple 和 list 方法能够得到对应的打包结果
# 如果各个迭代器的元素数量不一致,则返回列表的列表长度与最短的迭代对象相同,利用 * 号操作符，可以将元组解压为列表。

a = [1, 2, 3]
b = [4, 5, 6]
c = [4, 5, 6, 7, 8]
z1 = zip(a, b)
z2 = zip(a, c)
z3 = zip(a, b, c)
# 以下结果都返回一个对象
print(zip(a,c))
print(f"z1的结果是{z1}")
print(f"z2的结果是{z2}")
print(f"z3的结果是{z3}")
print("-" * 88)
# 最短的对象是a 长度为3
print(f"z1的list结果是{list(z1)})")
print(f"z2的list结果是{list(z2)}")
print(f"z3的list结果是{list(z3)}")

print(tuple(zip(a, c)))
print(tuple(zip(c, b)))
print(f"z1的tuple结果是{tuple(z1)}")
# 如果上述 list 不注释掉此处结果会为空,zip对象” 是一个迭代器。 迭代器只能前进，不能后退。
# 在list进行迭代时迭代器的内部指针已经指向了内部的最后一个元组，然后到了下面执行列表生成式的时候，迭代器只能前进不能后退，所以指针没有被重置，可是迭代器已经没有元组可返回了，所以 打印出来的是 空tuple。

# print(f"z2的tuple结果是{tuple(z2)}")
# print(f"z3的tuple结果是{tuple(z3)}")
print("-" * 88)
# 往往用于循环迭代的场景
for i, j, k in zip(a, b, c):
    print(i, j, k)
print("-" * 88)
L1, L2, L3 = list('abc'), list('edf'), list('hij')

for i, j, k in zip(L1, L2, L3):
    print(i, j, k)


print("-" * 88)
# 当需要对两个列表建立映射时,可以利用zip对象
zip_dict = dict(zip(L1,a))
print(zip_dict)

# 使用* 进行解压
ziped = list(zip(L1,L2,L3))
print(ziped)
print(*ziped)  # 解压后的对象为原来的列表