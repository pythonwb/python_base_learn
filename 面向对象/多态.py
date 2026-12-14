"""
多态:指的是多种状态下,即完成某个行为时,使用不同的对象会得到不同的方法导致不同的状态
指的就是“多种形态"即便不知道一个变量所引用的对象到底是什么类型，仍然可以通过这个变量调用对象的方法。
在程序运行过程中根据变量所引用对象的数据类型，动态决定调用哪个对象中的方法
Python语言中的多态，根本不关心对象的数据类型，也不关心类之间是否存在继承关系，只关心对象的行为(方法)。
只要不同的类中有同名的方法，即可实现多态
"""


# 案例演示

# 定义一个动物的类
class Animal:  # 包含抽象方法的类 称之为抽象类
    def speak(self):
        pass  # 方法体是空实现的(pass)称之为抽象方法


# 定义 一个狗的子类,继承动物的父类
class Dog(Animal):  # 对父类进行继承
    def speak(self):  # 对父类的方法进行重写
        print("汪汪汪")


# 定义一个猫的子类继承动物的父类

class Cat(Animal):  # 继承Animal的父类
    def speak(self):  # 对父类的方法进行重写
        print("喵喵喵")



# 上面的2个类都有一个同名的方法.speak
# 定义一个类参数的函数接收父类
def make_noise(animal: Animal):  # 函数(方法)形参声明接收父类对象
    animal.speak()  # 调用类的方法  # 实际传入子类的对象进行工作


# 定义两个对象
dog = Dog()
cat = Cat()

# 将对象传入函数
# 观察结果发现 同一个函数调用了同一个父类,却调用了不同的子类对象的方法,输出了不同的结果,用以获得同一行为,不同状态,这便是多态
make_noise(dog)  # 输出:汪汪汪
make_noise(cat)  # 输出:喵喵喵


# 抽象类(接口)
# 抽象类好比定义了一个标准
# 包含了一些抽象的方法,要求子类去实现

class Animal:  # 包含抽象方法的类 称之为抽象类
    def speak(self):
        pass  # 方法体是空实现的(pass)称之为抽象方法


# 定义一个空调类

class AC:
    def cool_wind(self):
        """制冷"""
        pass

    def hot_wind(self):
        """制热"""
        pass

    def swing_l_r_wind(self):
        """左右摆风"""
        pass


# 定义子类
class Mide_AC(AC):
    def cool_wind(self):
        print("美的核心制冷科技")

    def hot_wind(self):
        print("美的核心制热科技")

    def swing_l_r_wind(self):
        print("美的核心排风科技")


class Hair_Ac(AC):
    def cool_wind(self):
        print("海尔核心制冷科技")

    def hot_wind(self):
        print("海尔核心制热科技")

    def swing_l_r_wind(self):
        print("海尔核心排风科技")



# 定义一个函数
def make_cool(ac:AC):
    ac.cool_wind()



meidi =Mide_AC()
hair = Hair_Ac()

make_cool(meidi)
make_cool(hair)
