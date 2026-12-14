# 定义一个即时类用于计算消耗时间
import time


class Timer:
    def __init__(self, func):
        self.func = func

    # 这个地方,重写了__call__方法
    # __call__() 方法是Python中的一个特殊方法（也称为魔术方法），用于使对象实例可以像函数一样被调用。
    def __call__(self, *args, **kwargs):
        # self.args=args
        # self.kwargs=kwargs
        ret = self.func(*args, **kwargs)
        start_time = time.time()
        print(f"耗时:{time.time() - start_time}")
        return ret


@Timer
def add(x, y):
    return x + y


# 等价于
# Timer(add) # 相当于add变成了Timer 类的一个对象,然后add这个函数被传进了Timer 这个类之中
print(add(1, 9))
print(dir(object))


# 演示类装饰器带参数
class Timer2:
    def __init__(self, prefix):  # 接收装饰器参数
        self.prefix = prefix

    def __call__(self, func):  # 接收被装饰函数
        def wrapper(*args, **kwargs):
            start_time = time.time()  # ✅ 正确开始计时
            ret = func(*args, **kwargs)
            print(f"{self.prefix}耗时:{time.time() - start_time}")
            return ret

        return wrapper


# 使用Timer2装饰器，设置前缀为curr_time
@Timer2(prefix='curr_time')
# 定义sub函数，参数为x和y
def sub(x, y):
    # 返回x减去y的结果
    return x - y


sub(10, 4)


#
def add_str(cls):
    def __str__(self):
        return str(self.__dict__) # 返回其实例属性的字典 ,obj.__dict__ : 对象的属性字典
    cls.__str__ = __str__
    return cls


@add_str
class MyObject:
    def __init__(self, a, b):
        self.a = a
        self.b = b


# 上面写法等价于
MyObject = add_str(MyObject)
Ob=MyObject(1,3)
print(Ob)
