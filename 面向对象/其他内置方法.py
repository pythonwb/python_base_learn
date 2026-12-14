
'''
运算符             特殊方法                         功能描述
+                 __add__()                     执行加法运算
-                 __sub__()                     执行减法运算
<,<=,==      __lt__(),  __le__(),__eq__()       执行比较运算
>，>=，!=     __gt__(),__ge__(),__ne__(),        执行比较运算
*,/         __mul_()，___truediv__()             执行乘法运算，非整除运算
%，//       __ mod__()， __floordiv__()           执行取余运算，整除运算
**           __pow__()                            执行幂运算
'''

"""
其他内置方法的演示
"""
# 案例演示
a=10
b=20
print(a)  # Python中一切皆对象
print(a+b) # 30
# 使用对象的方法实现
print(a.__add__(b)) # 30 可以发现+其实调用的就是__add()__这个内置方法

class Student:
    def __init__(self, name, age, tel):  # 可以对变量进行赋值
        self.name = name
        self.age = age
        self.tel = tel

    # __str__魔术方法 可以将对象的内存地址转为可以直接访问的对象
    def __str__(self):
        return f'Student 类对象中,我的名字是{self.name},我的年龄是{self.age}'

    # __lt__魔术方法,可以用于比较<的情况,返回结果为布尔值
    def __lt__(self, other):
        print(self.age <= other.age)

    # __le__魔术方法,可以用于<= 的情况,返回结果为布尔值
    def __le__(self, other):
        print(self.age <= other.age)

    # __eq__魔术方法
    def __eq__(self, other):
        return self.age == other.age


stu1 = Student('张飞',55,262611)
stu2 = Student('刘备',88,62656626)
print(stu2.age < stu1.age)
print(stu2.age <= stu1.age)
print(stu2.age == stu1.age)

