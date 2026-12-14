'''

特殊属性                    功能描述
obj.__dict__               对象的属性字典
obj.__class__              对象所属的类
class.__bases __           类的父类元组
class.__ base__            类的父类
class.__mro__              类的层次结构
class.__subclasses__()     类的子类列表
'''


class A:
    pass


class B:
    pass


class C(A, B):  # 继承A,B两个类
    def __init__(self, name, age):
        self.name = name
        self.age = age


# 创建类对象
a = A()
b = B()
c = C('诸葛亮', 55)

print(f"对象a的属性字典{a.__dict__}")  # 对象a的属性字典{}
print(f"对象b的属性字典{b.__dict__}")  # 对象b的属性字典{}
print(f"对象c的属性字典{c.__dict__}")  # 对象c的属性字典{'name': '诸葛亮', 'age': 55}

print(f"对象a所属的类{a.__class__}")  # 对象a所属的类<class '__main__.A'>
print(f"对象b所属的类{b.__class__}")  # 对象b所属的类<class '__main__.B'>
print(f"对象c所属的类{c.__class__}")  # 对象c所属的类<class '__main__.C'>

print(f"A类的父类元组{A.__bases__}")  # A类的父类元组(<class 'object'>,)
print(f"B类的父类元组{B.__bases__}")  # B类的父类元组(<class 'object'>,)
print(f"C类的父类元组{C.__bases__}")  # C类的父类元组(<class '__main__.A'>, <class '__main__.B'>)
# 层次结构可以看出继承了哪些类
print(f'A类的层次结构为:{A.__mro__}') # A类的层次结构为:(<class '__main__.A'>, <class 'object'>)
print(f'C类的层次结构为:{C.__mro__}') # C类的层次结构为:(<class '__main__.C'>, <class '__main__.A'>, <class '__main__.B'>, <class 'object'>)

