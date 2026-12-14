"""
并行进程案例演示
"""
# 多个进程之间的通信,数据是否共享
from multiprocessing import Process
import os, time


a = 100
def add(x):
    print('子进程1开始执行')
    global a
    a += 20
    time.sleep(1)
    print('子进程1执行结束,a=%s' % a)


def sub(y):
    print('子进程2开始执行')
    global a
    a -= 50
    time.sleep(1)
    print('子进程2执行结束,a=%s' % a)


if __name__ == '__main__':
    print('主进程开始执行')
    print('a=%s'%a)
    # 创建加法子进程
    p1 = Process(target=add, args=(a,))
    # 创建减法子进程
    p2 = Process(target=sub, args=(a,))

    # 启动子进程,并且加入阻塞
    p1.start()
    p1.join()
    p2.start()
    p2.join()

    print('主进程执行完毕')
    print('a=%s'%a)


# 以上演示发现并没有实现数据共享
# 主进程开始执行
# a=100
# 子进程1开始执行
# 子进程1执行结束,a=120
# 子进程2开始执行
# 子进程2执行结束,a=50
# 主进程执行完毕
# a=100
