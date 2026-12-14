# 变量的赋值,只是形成了两个变量,实际上还是指向同一个对象
# 浅拷贝:拷贝时，对象包含的子对象内容不拷贝，因此源对象与拷贝对象会引用同一个子对象
# 深拷贝：
# 使用copy模块的deepcopy函数，递归拷贝对象中包含的子对象源对象和拷贝对象所有的子对象也不相同


class CPU:
    pass


class DISK:
    pass


class Computer():
    # 计算机由硬盘和CPU组成
    def __init__(self, cpu, disk):
        self.cpu = cpu
        self.disk = disk


# 创建实例对象
cpu = CPU()
disk = DISK()

com = Computer(cpu, disk)
# 变量的赋值演示
com1 = com

print(com, '子对象的内存地址是:', com.cpu, com.disk)  # <__main__.Computer object at 0x00000250CDCA1C90> 子对象的内存地址是: <__main__.CPU object at 0x00000250CDCA1C10> <__main__.DISK object at 0x00000250CDCA1C50>
print(com1, '子对象的内存地址是:', com1.cpu, com1.disk)  # <__main__.Computer object at 0x00000250CDCA1C90> 子对象的内存地址是: <__main__.CPU object at 0x00000250CDCA1C10> <__main__.DISK object at 0x00000250CDCA1C50>
# 打印后发现其内存地址都是一样的,也就是说实际上只存在一个类对象


# 类对象的浅拷贝
import copy
com2=copy.copy(com) # com2是新产生的类对象
print(com, '子对象的内存地址是:', com.cpu, com.disk)  # <__main__.Computer object at 0x00000250CDCA1C90> 子对象的内存地址是: <__main__.CPU object at 0x00000250CDCA1C10> <__main__.DISK object at 0x00000250CDCA1C50>
print(com2, '子对象的内存地址是:', com2.cpu, com2.disk) # <__main__.Computer object at 0x0000023B7FDD7D10> 子对象的内存地址是: <__main__.CPU object at 0x0000023B7FF21850> <__main__.DISK object at 0x0000023B7FF21890>
# 打印之后发现,com2与com的内存地址不同(产生了新的类对象),但是子对象的都指向了同一个内存地址

# 类对象的深拷贝
com3 =copy.deepcopy(com)
print(com, '子对象的内存地址是:', com.cpu, com.disk)  # <__main__.Computer object at 0x00000250CDCA1C90> 子对象的内存地址是: <__main__.CPU object at 0x00000250CDCA1C10> <__main__.DISK object at 0x00000250CDCA1C50>
print(com3, '子对象的内存地址是:', com3.cpu, com3.disk) # <__main__.Computer object at 0x000001E5FFA8F950> 子对象的内存地址是: <__main__.CPU object at 0x000001E5FFA5F810> <__main__.DISK object at 0x000001E5FFA8FE10>
# 打印之后发现,无论是拷贝的对象还是其子对象内存地址都不一样了
