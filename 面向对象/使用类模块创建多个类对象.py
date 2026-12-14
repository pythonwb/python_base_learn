# 要求编写一个学生类,创建四个学生对象,将四个学生对象存储到列表之中,然后遍历列表并调用学生对象的方法

# 编写一个学生类
class Student():
    # 构造初始化方法
    def __init__(self, name, age, address):
        # 对实例属性进行赋值
        self.name = name
        self.age = age
        self.address = address

    # 构造学生对象的方法
    def say(self):
        print(f"大家好,我叫{self.name},我今年{self.age}岁,我来自{self.address}")


if __name__ == '__main__':
    # 创建四个学生对象
    # 构造学生字典信息
    student_dict = {'name': ['孙权', '刘备', '曹操'], 'age': [54, 56, 65], 'address': ['东吴', '西蜀', '北魏']}
    # 使用列表推导式生成对象列表
    stu_lst = [Student(name,age,ad) for name, age, ad in zip(student_dict['name'], student_dict['age'], student_dict['address'])]
    # 遍历学生列表并调用学生犯法
    for stu in stu_lst:
        print(type(stu))    # <class '__main__.Student'>
        print(stu.name)
        stu.say()

