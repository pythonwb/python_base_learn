"""
一个具体的实例配置如下:一个实验室，在任意的一个小时内，大约有10名学生在场，
这一小时中，每人会发起2次左右的打印，每次1~20页
多打印机的性能是:
以草稿模式打印的话，每分钟10页:
以正常模式打印的话，打印质量好，但速度下降为每分钟5页。

问题是:怎么设定打印机的模式，让大家都不会等太久的前提下尽量提高打印质量
这是一个典型的决策支持问题，但无法通过规则直接计算
我们要用一段程序来模拟这种打印任务场景，然后对程序运行结果进行分析，以支持对打印机模式设定的决策。
"""
from collections import deque
import random



# 定义一个任务的类
class Task:
    def __init__(self,time):
        self.timestamp=time
        self.pages=random.randrange(1,21)

    def get_stamp(self):
        return self.timestamp

    def get_pages(self):
        return self.pages

    def waittime(self,currenttime):
        pass








# 定义一个打印机的类
# 具备以下方法:每次打印用时1s,打印是否忙,打印新的任务

class Print:
    def __init__(self, ppm):
        self.pagerate = ppm  # 打印速度
        self.current_task = None  # 打印任务
        self.time_remaining = 0  # 任务倒计时

    def tick(self):
        if self.current_task != None:
            self.time_remaining = self.time_remaining - 1
            if self.time_remaining <= 0:
                self.current_task = None

    def busy(self):
        if self.current_task == None:
            return False
        else:
            return True

    def start_next(self,newtask):
        self.current_task=newtask
        self.time_remaining=newtask.getPages()*60/self.pagerate
