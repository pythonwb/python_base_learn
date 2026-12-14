import threading
from threading import Thread
import time

# 售票系统演示
thicket = 50  # 代表50 张票


# 定义一个售票函数
def sal_ticket():
    global thicket
    # 每个窗口假设有100人
    for i in range(100):
        if thicket > 0:
            print(f"当前{threading.current_thread().name}正在售票第{thicket}张票,当前余票为{thicket - 1}")
            thicket -= 1

            print("购买成功")

            print(f"剩余票量为{thicket}")
            time.sleep(1)
        else:
            return "余票不足,请退出"


if __name__ == '__main__':
    # 创建三个线程,分别代表3个窗口
    for i in range(3):
        t = Thread(target=sal_ticket)
        # 启动线程
        t.start()
        # t.join()
# 节选:当前Thread-1 (sal_ticket)正在售票第14张票,当前余票为13当前Thread-3 (sal_ticket)正在售票第14张票,当前余票为13
# 会发现两个线程在出售同一张票,这是不安全的
