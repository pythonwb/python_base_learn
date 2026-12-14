# 声明一个类

class Student:
    def __init__(self, student_lst):
        self.student_lst = student_lst


s = Student(['张三', '李四', '王五'])

# 如何迭代类的实例属性呢?

# 通过for 循环的方法

for stu in s.student_lst:
    print(stu)


# note 是否还有其他方法可以实现呢?

# note 魔术方法:__getitem__

class Student2:
    def __init__(self, student_lst):
        self.student_lst = student_lst

    # note 通过魔术方法让类具有序列的属性
    def __getitem__(self, item):
        return self.student_lst[item]


s2 = Student2(['张三', '李四', '王五'])

# 可以发现加入__getitem__的魔术方法之后,我们可以直接迭代类的实例属性,而不用再次通过先获取实例属性的方法再去迭代

for stu in s2:
    print(stu)

# 对实例进行切片
# 访问第二个元素
print(s2[1])  # 李四

print(s2[1:]) # ['李四', '王五']

suit_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)
print(suit_values)