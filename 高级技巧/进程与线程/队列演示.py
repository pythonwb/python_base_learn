from multiprocessing import Queue,Process

import time

a = 100


def write_msg(q):  # q 队列
    global a
    # 当队列未满时入队
    if not q.full():
        for i in range(6):
            a -= 10
            q.put(a)  # 入队
            print('入队时a的值为:', a)


def read_msg(q):
    global a
    # 当队列不为空时出队
    while not q.empty():
        print('出队时a的值为:',q.get())



if __name__ == '__main__':
    print('主进程开始执行')
    q=Queue()#没有指定参数,说明接受的队列为无限大
    # 创建两个子进程
    p1=Process(target=write_msg,args=(q,))
    p2 = Process(target=read_msg,args=(q,))
    # 启动子进程
    p1.start()
    p2.start()
    # 加入阻塞
    p1.join()
    p2.join()
    print('主进程执行结束')