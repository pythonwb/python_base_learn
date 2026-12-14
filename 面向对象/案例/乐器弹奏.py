'''
实战三:使用面向对象思想实现乐器弹奏需求:乐手可以弹奏不同的乐器从而发出不同的声音。可以弹奏的乐器包括二胡、钢琴和琵琶。
定义乐器类Instrument，包括方法make _sound()定义乐器类的子类:二胡Erhu、钢琴Piano和小提琴Violin，
定义一个函数可以弹奏各种乐器play(instrument )，测试给乐手不同的乐器让他弹奏

'''


class Instrument():
    def make_sound(self):
        pass

#定义二胡类
# 继承父类
class Erhu(Instrument):
    # 重写父类方法
    def make_sound(self):
        print('我在弹奏二胡')




#定义钢琴类
class Piano():
    def make_sound(self):
        print('我在弹奏钢琴')

class Violin():
    def make_sound(self):
        print('我在弹奏小提琴')


# 定一个函数实现测试给乐手不同的乐器让他弹奏
def play(instrument):
    instrument.make_sound()



eh=Erhu()
pi=Piano()
vi=Violin()
play(eh)
play(pi)
play(vi)