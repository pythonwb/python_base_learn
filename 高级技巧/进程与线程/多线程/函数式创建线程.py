# 函数式创建线程的语法结构
# t=Thread(group,target,name,args,kwargs)
# 线程的运行顺序取决于CPU的资源调度
'''
参数说明:
1) group:创建线程对象的进程组
2)target:创建的线程对象所要执行的目标函数
3)name:创建线程对象的名称，默认为“Tread-n”
4)args:用元组以位置参数的形式传入target对应函数的参数
5)kwargs:用字典以关键字参数的形式传入target对应函数的参数
'''

import threading
from threading import Thread
import time


# 编写一个函数
def test():
    for i in range(3):
        time.sleep(1)
        print(f"当前执行的是线程是{threading.current_thread().name},正在执行{i}")



if __name__ == '__main__':
    star_time = time.time()
    # 创建多线程对象
    lst = [Thread(target=test) for i in range(3)]
    for item in lst:  # item的数据类型是Threading
        # 启动线程
        item.start()
        # 加入阻塞
    for item in lst:
        item.join()
    print('主进程执行完毕,耗时:', time.time() - star_time)

# 每一个线程都会执三次循环
# 三个线程之间并发执行,执行顺序取决于CPU调度
