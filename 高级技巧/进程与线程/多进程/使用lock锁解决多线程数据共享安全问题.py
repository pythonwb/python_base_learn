import threading
from threading import Thread, Lock
import time

# 售票系统演示
thicket = 50  # 代表50 张票
lock_obj = Lock()  # 创建锁对象


# 上锁原则:尽可能在代码少的地方上锁,保证执行效率

# 定义一个售票函数
def sal_ticket():
    global thicket
    # 每个窗口假设有100人
    for i in range(100):
        # 给数据加锁
        lock_obj.acquire()  # 上锁
        if thicket > 0:
            print(f"当前{threading.current_thread().name}正在售票第{thicket}张票,当前余票为{thicket - 1}")
            thicket -= 1
            print("购买成功")
            print(f"剩余票量为{thicket}")
            time.sleep(1)
        else:
            return "余票不足,请退出"
        lock_obj.release()  # 解锁


if __name__ == '__main__':
    # 创建三个线程,分别代表3个窗口
    for i in range(3):
        t = Thread(target=sal_ticket)
        # 启动线程
        t.start()
        # t.join()
