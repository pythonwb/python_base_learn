# note 常用属性和方法:
'''
方法/属性名称         功能描述
name                当前进程实例别名，默认为Process-N
pid                 当前进程对象的PID值
is alive()          进程是否执行完，没执行完结果为True，否则为False
join(timeout)       等待结束或等待timeout秒
start()             启动进程
run()              如果没有指定target参数，则启动进程后，会调用父类中的run方法
terminate()         强制终止进程

'''

from multiprocessing import Process
import os, time


# 创建函数作为子进程
def subprocess(name):
    print(f"子进程PIP:{os.getpid()},父进程PIP{os.getppid()}----{name}")
    time.sleep(1)


def subprocess2(name):
    print(f"子进程2PIP:{os.getpid()},父进程PIP{os.getppid()}----{name}")
    time.sleep(1)


if __name__ == '__main__':
    # 主进程
    print('开始执行主进程')

    # 创建10个子进程
    for i in range(5):
        # 创建第一个子进程
        p1 = Process(target=subprocess, args=('测试1',))  # 以元组进行进行传入参数
        # 创建第二个子进程
        p2 = Process(target=subprocess2, args=('测试2',))
        # 启动子流程
        p1.start()
        p2.start()
        # 判断流程是否执行完毕,is alive() 判断进程是否执行完，没执行完结果为True，否则为False
        print(f"{p1.name} 是否执行完毕:{'否' if p1.is_alive() else '是'}")
        print(f"{p2.name} 是否执行完毕:{'否' if p2.is_alive() else '是'}")

        print(p1.name,'pid是',p1.pid)
        print(p2.name,'pid是',p2.pid)

        # 加入阻塞让程序按照指定顺序执行

        p1.join()   # 主进程等待p1执行结束
        p2.join()   # 主进程等待p2执行结束

        print(f"{p1.name} 是否执行完毕:{'否' if p1.is_alive() else '是'}")
        print(f"{p2.name} 是否执行完毕:{'否' if p2.is_alive() else '是'}")

        # 终止进程
        p1.terminate()
        p2.terminate()

    print('父进程执行完毕')

