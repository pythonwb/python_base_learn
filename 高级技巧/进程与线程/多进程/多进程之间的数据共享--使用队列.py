# 使用队列实现多进程之间的数据共享
'''
方法名称                功能描述
qsize()                     获取当前队列包含的消息数量
empty0)                     判断队列是否为空，为空结果为True，否则为False
full()                      判断队列是否满了，满结果为True，否则为False
get(block=True)             获取队列中的一条消息，然后从队列中移除，block默认值为True
get nowait()                相当于get(block=False),消息队列为空时，抛出异常
put nowait(item)            将item消息放入队列,block默认为True
put(item,block=True)        相当于put(item,block=False)

'''

# 案例演示:

from multiprocessing import Queue

if __name__ == '__main__':
    # 创建队列
    q = Queue(4)  # 最多可以接受3个信息
    print("队列是否为空", q.empty())  # True
    print("队列是否为满", q.full())  # False
    # 向队列中添加信息
    q.put('hello')
    q.put('world')
    #
    q.put('python ')
    print("队列是否为空", q.empty())  # False
    print("队列是否为满", q.full())  # False
    # 查看队列中信息个数(排队数目)
    print('队列中消息个数为:', q.qsize())  # 3
    # 出队
    print(q.get(block=True))  # hello
    print('队列中消息个数为:', q.qsize())  # 2
    # 入队
    q.put_nowait('sql')
    q.put_nowait('html')
    # q.put('html') #put 方法不会报错,但是会一直等待,等待空的位置出来
    q.put('html', block=False, timeout=2)  # 如果设置block参数为FALSe ,设置等待超时时长就能抛出异常
    # q.put_nowait('c++') # queue.Full 入队数量不能超过总数量
    print('队列中消息个数为:', q.qsize())  # 4
    # 遍历队列
    if not q.empty():
        for i in range(q.qsize()):
            print(q.get())

    print('队列是否为空:', q.empty())
    print("队列是否为满", q.full())
    print('队列中消息个数为:', q.qsize())
