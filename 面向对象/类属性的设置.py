class Student:
    def __init__(self, name, gender):
        self.name = name
        self.__gender = gender  # 设置私有实例属性

    # @property 修改方法,将方法变为属性
    @property
    def gender(self):
        return self.__gender

    # 将gender 这个属性设置为可修改的属性,采用装饰器对原函数进行修饰
    @gender.setter
    def gender(self, value):
        if not value in ['男', '女']:
            print('性别设置有误,已经默认设置为男')
            self.__gender = '男'
        else:
            self.__gender = value


stu = Student('叶凡', '男')
# 可以发现此时可以获取私有实例属性的值了
print(stu.gender)  # stu.gender 会执行stu.gender()方法
# 尝试修改属性值
stu.gender = '女'  # AttributeError: property 'gender' of 'Student' object has no setter
# 将属性设置为可修改之后再尝试
print(stu.gender)  # 女
