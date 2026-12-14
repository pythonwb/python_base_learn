'''
动态绑定类属性和方法演示
'''


class Student:
    # 添加自定义方法
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f'{self.name}在吃饭')


# 实例化对象
stu1 = Student('张三', 20)
stu2 = Student('李四', 18)
# 打印内存地址
print(id(stu1))
print(id(stu2))
print('为stu2动态绑定性别属性')
# note 为stu2新增一个类属性
stu2.gender = '男'
print(stu1.name, stu1.age)  # stu1 无法调用 gender这个属性为stu2所独有
print(stu2.name, stu2.age, stu2.gender)


# print(stu1.name,stu1.age,stu1.gender) 此处程序会报错,因为Student这个类中并没有gender这个属性

# -----------动态的绑定方法------
# 定义一个方法
def math(x: int, y: int):
    print(f'我会数学运算,这两数之和为{x + y}')


# note 动态的绑定方法,给stu2新增一个方法
stu2.math = math
stu2.math(1, 2)
# stu1.math(2,3) 会报错,因为 Student并没有这个方法
