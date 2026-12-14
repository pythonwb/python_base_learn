"""
多线程编程演示
"""
import time
import threading

#
# def sing():
#     while True:
#         print(f"我在唱歌")
#         time.sleep(1)
#
#
# def dance():
#     while True:
#         print(f"我在跳舞")
#         time.sleep(1)
#
#
# def rpa():
#     while True:
#         print(f"我在Rpa")
#         time.sleep(1)
#
#
# if __name__ == '__main__':
#
#     s = threading.Thread(target=sing)
#     d = threading.Thread(target=dance)
#     # d = threading.Thread(target=dance())  # 错误实例.target 后面的函数不需要加()
#     r = threading.Thread(target=rpa)
#
#     # 启动多线程
#     s.start()
#     d.start()
#     r.start()

# 创建线程
import threading

t1 = threading.Thread()

# 线程池，推荐
from concurrent.futures import ThreadPoolExecutor as Pool
# 线程池，以多进程相同 API 实现，方便线程进程线程切换
from multiprocessing.dummy import Pool


def sing(msg):
    while True:
        print(msg)
        time.sleep(1)


def dance(msg):
    while True:
        print(msg)
        time.sleep(1)


def rpa(msg):
    while True:
        print(msg)
        time.sleep(1)


def haha(msg):
    while True:
        print(msg)
        time.sleep(1)


if __name__ == '__main__':
    # 开始多线程工作 target: 要执行的目标函数
    # 以元组形式传参
    s = threading.Thread(target=sing, args=('我要唱歌,哈哈哈',))  # 注意只有一个元素时后面需要加逗号,提示程序这是一个元组对象而不是一个简单的括号
    # 以字典的形式传参
    d = threading.Thread(target=dance,
                         kwargs={'msg': '我要跳拉丁舞', 'msg': '我要跳街舞'})  # 当以字典传入参数时,如果只有一个参数位置那么后面的会覆盖前面的
    # d = threading.Thread(target=dance())  # 错误实例.target 后面的函数不需要加()
    r = threading.Thread(target=rpa, args=('中国有嘻哈',))

    # 启动多线程
    # s.start()
    # d.start()
    # r.start()
    # 也可以将上面的现成组成一个线程列表 去遍历使用

    thredings = [threading.Thread(target=sing, args=('我要唱歌,哈哈哈',)),
                 threading.Thread(target=dance, kwargs={'msg': '我要跳拉丁舞', 'msg': '我要跳街舞'}),
                 threading.Thread(target=rpa, args=('中国有嘻哈',)),
                 threading.Thread(target=haha, args=('哈哈哈',))]

    for i in thredings:
        i.start()
