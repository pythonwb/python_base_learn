# 类私有属性的定义:

# 类属性与方法
# 类的私有属性
# __private_attrs：两个下划线开头，声明该属性为私有，不能在类的外部被使用或直接访问。在类内部的方法中使用时 self.__private_attrs。
#
# 类的方法
# 在类的内部，使用 def 关键字来定义一个方法，与一般函数定义不同，类方法必须包含参数 self，且为第一个参数，self 代表的是类的实例。
#
# self 的名字并不是规定死的，也可以使用 this，但是最好还是按照约定使用 self。
#
# 类的私有方法
# __private_method：两个下划线开头，声明该方法为私有方法，只能在类的内部调用 ，不能在类的外部调用。self.__private_methods。
#
# 实例
# 使用__的方法定义私有属性,对变量进行声明

# 定义一个类
class People:
    # 定义基本属性
    name = None
    age = None
    # 定义私有属性,私有属性在类外部无法直接进行访问
    __weight = 0

    # 定义一个构造方法
    def __init__(self, name, age, weight):
        self.age = age
        self._name = name  # self._name 表示是受保护的,只能本类和子类访问
        self.__weight = weight  # 内部使用时,不希望外部访问,加两个__ 表示内部私有属性只能类本身去访问

    def speak(self):
        print(f"你好我的名字叫{self._name},我的年龄是{self.age}")

    # 定义一个受保护的方法,一个下划线开头
    # 不想外部的人使用我的武技,只有子类和类本身可以使用
    def _wuji(self, wj):
        self.wj = wj
        print('只有类本身和子类可以访问')
        print(f"{self._name}的武技是{self.wj}")

    # 定义一个私有方法,其子类和本身可以使用
    # 功法秘诀,不希望被外部知道
    def __kf(self, gf):  # 私有方法
        print('只有定义的类可以访问')
        self.gf = gf
        print(f"{self._name}的功法是{self.gf}")

    def show(self):
        self.__kf(self.gf)  # 类本身访问私有方法
        self._wuji(self.wj)  # 类本身访问受保护的方法


people_one = People('叶凡', 99999, 88888)
people_one.speak()
print(people_one._name)  # 叶凡
print(people_one._wuji('天帝拳'))
print(people_one.age)  #

# people_one.kf('遮天法')
# AttributeError: 'people' object has no attribute 'Kf' 因为外部无法访问类的内部私有方法
# print(people_one.weight)
# 报错:'people' object has no attribute 'weight' 因为外部无法访问类的内部私有变量

# 查看实例的全部方法
print(dir(people_one))
'''
['_People__kf', '_People__weight', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__',
 '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__',
  '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', 
  '__sizeof__', '__str__', '__subclasshook__', '__weakref__', '_name', '_wuji', 'age', 'name', 'show', 'speak', 'wj']
'''
# note 如何访问私有方法? 使用实例属性._类名__私有方法的名字,但是不推荐
# 通过上面的观察我们发现,它的私有方法在内部被命名为:'_People__kf' 的形式,因此我们可以采用下面的这种形式进行调用
print(people_one._People__kf('遮天法'))  # 叶凡的功法是遮天法

#
