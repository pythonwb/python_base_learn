
# 赋值引用
a = {1: [1,2,3]}
b = a
a[1].append(4)
print(a)
print(b)
print(id(a))
print(id(b))
# {1: [1, 2, 3, 4]}
# {1: [1, 2, 3, 4]}
# 2105574249664
# 2105574249664

# b = a: 赋值引用，a 和 b 都指向同一个对象


print('*'*88)

# 浅拷贝

c = a.copy()
a[1].append(5)
print(a)
print(c)
print(id(a))
print(id(c))
# b = a.copy(): 浅拷贝, a 和 b 是一个独立的对象，但他们的子对象还是指向统一对象（是引用）。
print('*'*88)

# 深拷贝
import copy


d= copy.deepcopy(a)
print(id(a[1].append(6)))
print(a)
print(d)
print(id(a))
print(id(d))

# b = copy.deepcopy(a): 深度拷贝, a 和 b 完全拷贝了父对象及其子对象，两者是完全独立的。