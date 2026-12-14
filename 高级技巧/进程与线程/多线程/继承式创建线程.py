'''
创建线程的方式
使用Thread子类创建线程的操作步骤是
1)自定义类继承threading模块下的Thread类
2)实现run方法
继承式的创建可以在run方法中直接定义需要执行的线程,更方便管理
'''
import threading
from threading import Thread
import time


# 自定义一个类
class SubThread(Thread):
    # 编写一个初始化方法,用来传入变量
    def __init__(self,name):
        # 调用父类的初始化方法,以确保子类能够正确地继承父类的属性和行为
        super().__init__()
        self.name = name

    # 重写run方法
    def run(self) -> None:
        # 让其每次循环三次
        for i in range(3):
            print(f'当前执行的线程是{threading.current_thread().name},执行的任务是{i}')


if __name__ == '__main__':
    star_time = time.time()
    print("主进程开始执行")
    # 创建子线程对象
    lst = [SubThread(i) for i in range(3)]
    for item in lst:
        item.start()
    for item in lst:
        item.join()

    print(f'主进程执行完毕,一共耗时:{time.time() - star_time}')
