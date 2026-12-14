"""
类(Class): 用来描述具有相同的属性和方法的对象的集合。它定义了该集合中每个对象所共有的属性和方法。对象是类的实例,类的命名尽量以大写字母开头。
方法：类中定义的函数。
类变量：类变量在整个实例化的对象中是公用的。类变量定义在类中且在函数体之外。类变量通常不作为实例变量使用。
数据成员：类变量或者实例变量用于处理类及其实例对象的相关的数据。
方法重写：如果从父类继承的方法不能满足子类的需求，可以对其进行改写，这个过程叫方法的覆盖（override），也称为方法的重写。
局部变量：定义在方法中的变量，只作用于当前实例的类。
实例变量：在类的声明中，属性是用变量来表示的，这种变量就称为实例变量，实例变量就是一个用 self 修饰的变量。
继承：即一个派生类（derived class）继承基类（base class）的字段和方法。继承也允许把一个派生类的对象作为一个基类对象对待。
例如，有这样一个设计：一个Dog类型的对象派生自Animal类，这是模拟"是一个（is-a）"关系（例图，Dog是一个Animal）。
实例化：创建一个类的实例，类的具体对象。
对象：通过类定义的数据结构实例。对象包括两个数据成员（类变量和实例变量）和方法。
"""
# 自定义类的语法结构
'''
calss 类名() 括号可以写也可以省略
    pass
'''
# 创建对象的语法结构
# 对象名 = 类名()

# note 类属性和方法:

class Student:
    native_place = '南京'  # 直接写在类里面的变量,称为类属性

    # 初始化方法方法(是方法(类似函数)就可像函数一样传入参数
    def __init__(self, name, age, address):  # Note: name, age, address 是方法的参数,是局部变量,其作用域为 整个 __init__方法 ,在调用这个类的时候必须传入的参数
        self.name = name  # name 是局部变量, self.name 称为实例属性,此处进行了一个赋值操作,将name的值赋予给这个实体对象
        self.age = age  # 实例的名称可以和局部变量的名称相同,实例属性可以在整个类之中去使用
        self.address = address
        # 也可以直接创建一个属性
        self.classify="人类"        # 定义实例的属性为人类

    # 定义在类中的函数称为方法,自带一个参数self
    # 实例方法
    def eat(self, food: str = '北京烤鸭'):
        print(f'学生{self.name}吃饭吃的是{food}') # note 注意:在此处我们不能使用 name 这个变量,这个变量的作用域只在 __init__ 这个初始化方法中,因此要使用实例属性也就是self.name

    # 静态方法,在静态方法中不能调用实例属性,也不能调用实例方法
    @staticmethod
    def method():
        # print(self.name) # 报错 NameError: name 'self' is not defined
        print('我用使用了staticmethod进行修饰,所以我是静态方法')

    # 类方法,在类方法中不能调用实例属性,也不能调用实例方法
    @classmethod
    def cm(cls): # cls 是class的简写
        # print(self.name) # 报错 NameError: name 'self' is not defined
        print('我使用了classmethod方法进行修饰,所以我是类方法')


# 实例化对象
stu1 = Student('朱棣', 30, '北京')
# 打印实例属性
print(stu1.name,stu1.age,stu1.address)
print(stu1.classify) # 人类
# 类属性,直接使用类名.打点调用
print(Student.native_place)
# 调用类的方法
stu1.eat('北京烤鸭')
print(stu1.native_place)
print('类方法的使用----------')
stu1.cm()
print('静态方法的使用----------')
stu1.method()


# 类(Class): 用来描述具有相同的属性和方法的对象的集合。它定义了该集合中每个对象所共有的属性和方法。对象是类的实例。
# 定义一个类:
# 设计一个学生的类用来存储信息
class Student:
    Name = None  # 类的属性,直接写在类里面的方法称为类的属性
    age = None
    gender = None

    # 定义一个类的实例方法
    def say_hi(self):  # 关键字参数Self
        print(f"你好我的名字叫{self.Name},今年{self.age}")

    def say_hi2(self, msg):  # self 参数是默认的,
        print(f"大家好，我是：{self.Name}，{msg}")


# 在类之类定义的称为方法,在类之外定义的称为函数

# 定义一个对象, 实例化类
stu = Student()
# 给变量赋值
stu.Name = '张飞'
stu.age = '33'
stu.gender = '难'
# 调用类的方法
stu.say_hi()  # 你好我的名字叫张飞,今年33
stu.say_hi2('我喜欢打篮球')
stu.say_hi2('我的兵器是丈八蛇矛')

"""
演示类和对象的关系，即面向对象的编程套路（思想）
"""


# 设计一个闹钟类,类就是一个设计器,通过这个设计器获得所需要的对象,便是面向对象编程
class Clock:
    id = None  # 序列化
    price = None  # 价格

    def ring(self):
        import winsound
        winsound.Beep(2000, 3000)


# 构建2个闹钟对象并让其工作
clock1 = Clock()
clock1.id = "003032"
clock1.price = 19.99
print(f"闹钟ID：{clock1.id}，价格：{clock1.price}")
# clock1.ring()

clock2 = Clock()
clock2.id = "003033"
clock2.price = 21.99
print(f"闹钟ID：{clock2.id}，价格：{clock2.price}")
clock2.ring()

"""
演示类的构造方法
"""


# 演示使用构造方法对成员变量进行赋值
# 构造方法的名称：__init__
# 可以实现在创造类对象(创建类)时,会自动执行
# 可以在创建类对象时,将传入参数自动传递给__init__ 方法使用

class student_init:
    name = None  # 此处可省略
    age = None  # 此处可省略
    gender = None  # 此处可省略

    # 定义一个初始化方法
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        print('student类创建了一个对象')
        print(f"我的,名字叫{name}")


stu1 = student_init('张飞', '66', '男')  # 此处一行代码实现了前面三行代码的功能
print(stu1.name)
print(stu1.age)
print(stu1.gender)
