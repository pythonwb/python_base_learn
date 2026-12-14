"""
子类（派生类 DerivedClassName）会继承父类（基类 BaseClassName）的属性和方法。
一个子类可以继承N个父类
BaseClassName（实例中的基类名）必须与派生类定义在一个作用域内。
除了类，还可以用表达式，基类定义在另一个模块中时这一点非常有用:

"""


# 一个父类可以拥有多个子类 ,案例演示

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

    def show(self):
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


# 一个子类也可以有多个父类

# 多继承

class FatherA():
    def __init__(self, age):
        self.age = age

    def show_a(self):
        print('父类A中的方法')


class FatherB():
    def __init__(self, name):
        self.age = name

    def show_b(self):
        print('FatherB中的方法')


class Son(FatherA, FatherB):
    def __init__(self, age, name, gender):
        # 此时不能使用super().去调用,因为无法判断调用的是哪个父类
        # 采用父类名.去调用,格式:父类名__init__(self,变量名,...)
        FatherA.__init__(self, age)
        self.name = name
        FatherB.__init__(self, name)
        self.gender = gender


son1 = Son(11, '菲菲', '女')
son1.show_a()  # 父类A中的方法
son1.show_b()  # FatherB中的方法


# 单继承

# 定义一个父类
class xiaomi_1:  # 小米1代
    IMEI = None  # 手机序列号
    producer = 'id01'  # 生产序列号

    def call_by_4g(self):
        print('已开启4g网络')


# 定义一个子类去继承父类
class xiaomi_2(xiaomi_1):  # 小米2代
    FACE_ID = '007'

    def call_by_5g(self):
        print("已经开启5G网络")


phone = xiaomi_2()  # 将新的子类实例化成为对象
print(phone.producer)
phone.call_by_4g()  # 因为继承了xiaomi_1 这个父类,所以就能够调用父类的方法
phone.call_by_5g()


# 多继承
# 定义多个父类
class NFCReacder:
    def read_card(self):
        print('读取完毕')

    def write_card(self):
        print('写入完毕')


class RemoteControl:
    rc_type = "红外遥控"

    def control(self):
        print("红外遥控开启了")


# 进行继承
# pass 关键字 可以使得语法完整
class MyPhone(xiaomi_2, NFCReacder, RemoteControl):
    pass


myphoe_one = MyPhone()
myphoe_one.control()
myphoe_one.read_card()
myphoe_one.write_card()


# 演示多继承下，父类成员名一致的场景,下左边的优先执行python从左至右搜索 即方法在子类中未找到时，从左到右查找父类中是否包含方法。
class wifi:
    def wi_fi(self):
        print('开启WiFi1.0版本')


class wifi_2:
    def wi_fi(self):
        print('开启wifi2.0')


# 注意下面两个子类的顺序
class wifi_3(wifi, wifi_2):
    pass


class wifi_4(wifi_2, wifi):
    pass


WF1 = wifi_3()
WF1.wi_fi()
WF2 = wifi_4()
WF2.wi_fi()
