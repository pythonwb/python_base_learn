import threading
from threading import Thread
import time


# 定义一个加法函数
a = 100


def add():
    print(f"子线程1开始执行")
    global a
    a += 10
    print(f'子线程1执行完毕a的值为{a}')


def sub():
    print(f"子线程2开始执行")
    global a
    a -= 30
    print(f'子线程2执行完毕a的值为{a}')

if __name__ == '__main__':
    print('主进程开始执行')
    add=Thread(target=add)
    sub= Thread(target=sub)
    add.start()
    sub.start()
    add.join()
    sub.join()
    print('主进程执行完毕')