from multiprocessing import Process
import os, time


# 语法结构

# class 子进程(Process):
#     pass
# 通过对类的继承和父类方法的重写来创建进程,本质性还是基于Process 这个类来进行创建进程
# 自定义一个类，去继承Process的父类
class Subprocess(Process):
    # 编写一个初始化方法,用来传入变量
    def __init__(self, name):
        # 调用父类的初始化方法,以确保子类能够正确地继承父类的属性和行为
        super().__init__()
        self.name = name

    # 重写父类中的run方法
    def run(self):
        print(f"子进程的pids是{os.getpid()},父进程的pid是{os.getppid()}")


if __name__ == '__main__':
    print('父进程开始执行')
    lst = []
    for i in range(1, 6):
        # 创建子进程
        p1 = Subprocess(f"子进程{i}")
        # 启动子进程
        p1.start()
        lst.append(p1)
    # 阻塞一下主进程
    for item in lst:
        item.join()

    print('父进程执行完毕')
