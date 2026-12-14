"""
方法重写
如果你的父类方法的功能不能满足你的需求，你可以在子类重写你父类的方法，实例如下：

"""


class Person:  # 默认基础object类
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"我的名字是{self.name},我今年{self.age}岁了")


# 定义一个Student类继承Person类
class Student(Person):
    # 编写初始化方法
    def __init__(self, name, age, stu_no):
        # name,age 在父类中已经有了,不再需要重新赋值,因此只需要重新调用父类的方法就行
        super().__init__(name, age)  # 调用父类的方法,将name age 传入父类的方法之后会自动进行赋值
        # 但是在 父类之中并没有stu_no 这个实例属性,不能直接调用,是子类自有的实例属性,因此要进行赋值
        # 对自有的实例属性进行赋值
        self.stu_no = stu_no
        # 重写父类方法

    def show(self):  # 新增了我的学号是
        print(f"我的名字是{self.name},我今年{self.age}岁了,我的学号是{self.stu_no}")


# 定义一个Doctor 类去继承Person类

class Doctor(Person):
    # 构造初始化方法
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department


stu1 = Student('张飞', 55, '001')
doctor = Doctor('华佗', 99, '医学部')
print(stu1.show())  # 我的名字是张飞,我今年55岁了,我的学号是001
print(doctor.show())  # 我的名字是华佗,我今年99岁了


class phone:
    IMEI = '001'  # 收集序列号

    def call_by_4G(self):
        print('已经开启4G通话')


# 定义子类,复写父类
class phone_pro(phone):
    IMEI = '007'  # 复写父类的成员属性

    def call_by_4G(self):
        print('已经开启4G+通话')  # 对父类的方法进行重写


# 在子类中调用父类成员
""""
一旦复写父类成员,那么类对象调用成员的时候就会调用复写后的新成员
如果需要使用被复写的父类的成员,使用以下特殊的调用方式
"""


# 方式1:
# 调用父类成员
# 使用成员变量:父类名.成员变量
# 使用父类的方法:父类名.成员方法(self)


# 方式2
# 使用成员变量 : super() .成员变量
# 使用成员方法 : super().成员方法
# 示例内容

class iphone:
    IMEI = '001'  # 收集序列号

    def call_by_4G(self):
        print('已经开启4G通话')


# 定义子类，复写父类
class my_phone(iphone):
    IMEI = '007'  # 复写父类的成员属性

    def call_by_4G(self):
        print(f"父类的序列号是{super().IMEI}")  # 使用关键字'super'调用父类的变量
        print(f"父类的序列号是{iphone.IMEI}")  # 使用父类名调用父类的方法
        super().call_by_4G()  # 调用父类的方法 ,使用关键字'super'调用父类的方法
        iphone.call_by_4G(self)  # 调用父类的方法 ,要加关键字 self
        print('开启多核运行模式')


my_iphone = my_phone()
my_iphone.call_by_4G()


class Parent:  # 定义父类
    def myMethod(self):
        print('调用父类方法')


class Child(Parent):  # 定义子类
    def myMethod(self):
        print('调用子类方法')


c = Child()  # 子类实例
c.myMethod()  # 子类调用重写方法
super(Child, c).myMethod()  # 用子类对象调用父类已被覆盖的方法
