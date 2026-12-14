import time
from threading import Thread
from queue import Queue


# 采用继承式创建

# 创建一个生产者类

class Producer(Thread):
    # 构造自定义方法
    def __init__(self, name, queue):
        # 调用父类的初始化方法,以确保子类能够正确地继承父类的属性和行为
        Thread.__init__(self, name=name)
        self.queue = queue

    # 重写父类的run方法
    def run(self):
        for i in range(6):
            print(f"{self.name}将产品{i}放入队列")
            # 放入队列
            self.queue.put(i)
            time.sleep(1)
            print("生产者完成了所有队列的存放")


# 创建一个消费者类
class Consumer(Thread):

    # 构造自定义方法
    def __init__(self, name, queue):
        # 调用父类的初始化方法
        super().__init__()
        self.name = name
        self.queue = queue

    # 重写父类的run方法
    def run(self):
        for i in range(6):
            print(f"{self.name},消费了{i}")
            self.queue.get(i)
            time.sleep(1)
            print('消费者完成了所有产品的消费')


if __name__ == '__main__':
    print('开始执行主程序')
    # 创建队列
    queue=Queue()
    # 创建生产者进程
    p=Producer('producer',queue)

    # 创建消费者进程
    c=Consumer('consumer',queue)

    # 启动线程
    p.start()
    c.start()
    # 阻塞进程
    p.join()
    c.join()

    print('主进程执行完毕')