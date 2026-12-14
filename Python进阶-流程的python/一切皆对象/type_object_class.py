"""
Python 中一切皆对象,包括函数,类,模块,类型等
所有的类,包括class类,都是type所创建的
"""

"""
python中的数据类型都是由类类型创建出来的
python中的类类型是由type类创建出来的

"""

a = 10
b = 'abc'

print(type(a))  # <class 'int'>
print(type(b))  # <class 'str'>

# 发现打印的结果都是数据类型的类

# 让我们尝试测试,int和str是否是type所创建的

print(type(int))  # <class 'type'>
print(type(str))  # <class 'type'>
# 发现int和str都是type所创建的

print(type(type))  # <class 'type'>


# python中所以对象都是type所创建的

class Student:
    pass


stu = Student()
print(type(stu))  # <class '__main__.Student'>,stu是Student类所创建的
print(type(Student))  # <class 'type'>,Student是type所创建的


# 测试继承之后的类

class MyStudent(Student):
    pass


my_stu = MyStudent()
print(type(my_stu))  # <class '__main__.MyStudent'>,my_stu是MyStudent类所创建的
print(type(MyStudent))  # <class 'type'>,MyStudent是type所创建的

# 探究python中的object类
# .__bases__ 可以查询当前类所继承的类
print(MyStudent.__bases__)  # (<class '__main__.Student'>,) 说明Student类是继承自Student类
print(int.__bases__)  # (<class 'object'>,),说明int类继承自object类
print(str.__bases__)  # (<class 'object'>,),说明str类继承自object类
print(Student.__bases__)  # (<class 'object'>,),在python3中,如果没有写继承关系,则默认为继承自object类

# note type创建了所有的对象
print(type(object))  # <class 'type'>,objdect基类也是type 创建
# note type 是否继承object呢?
print(type.__bases__)  # (<class 'object'>,),显然也是继承了object
"""
1.object是所有类的基类,(所有的类都默认继承了object)
2.object 是type所创建的
3.type 也继承了object类
# 很奇怪的特性是吧,有点鸡和蛋的关系,这是python的一个特性
"""
# 那么object又是继承了谁呢
print(object.__bases__)  # () ,发现object 谁也不继承

# 一切对象都是type创建的,那么type又是谁创建的
print(type(type))  # <class 'type'>,发现居然是我自己创建了我自己.......
"""
总结:
    1.type创建了所有的对象，也包含类对象(object)
    2、type在创建object基类同时也继承了object
    3.type是由自身创建的

"""
