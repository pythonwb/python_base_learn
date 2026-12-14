"""
装饰器其实也是一种闭包,期功能就是在不破坏原有功能的基础上,为目标函数增加新的功能
"""
'''
当我们谈论Python中的装饰器时，我们实际上是在谈论一种高级的函数功能，它允许你在不修改原始函数代码的情况下，对函数进行额外的操作。
装饰器本质上是一个函数，它接受一个函数作为参数，并返回一个新的函数。这个新的函数通常会在原始函数执行前后执行一些额外的逻辑。

下面让我们来详细解释一下函数装饰器的概念和用法：

1. **函数作为参数**：在Python中，函数是一等公民，这意味着函数可以作为参数传递给其他函数。这为装饰器提供了基础，因为装饰器本质上就是一个接受函数作为参数的函数。

2. **返回函数**：装饰器函数通常会定义一个内部函数，然后返回这个内部函数。这个内部函数会在原始函数执行前后执行一些额外的逻辑。

3. **@语法糖**：Python提供了`@`语法糖来简化装饰器的应用。通过在函数定义前加上`@装饰器函数名`，我们可以将装饰器应用到函数上。

下面是一个简单的装饰器示例，它会在函数执行前后输出一些信息：

```python
def my_decorator(func):
    def wrapper():
        print("Before the function is called.")
        func()
        print("After the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```

在这个示例中，`my_decorator`是一个装饰器函数，它接受一个函数作为参数，并返回一个新的函数`wrapper`。当我们使用`@my_decorator`将装饰器应用到`say_hello`函数上时，
实际上相当于执行了`say_hello = my_decorator(say_hello)`。这样，当我们调用`say_hello()`时，它会首先执行`wrapper`中的逻辑，然后再执行原始的`say_hello`函数。

装饰器是Python中非常强大和灵活的功能，它可以用于很多场景，比如日志记录、性能分析、权限检查等。希望这样的解释对你有所帮助。如果你有任何疑问或者需要进一步的解释，请随时告诉我。

'''


def get_multiple_func(n):
    def multiple(x):
        return n * x

    return multiple


double = get_multiple_func(2)  # 返回的是一个函数对象
triple = get_multiple_func(3)
print(double, type(double))  # <function get_multiple_func.<locals>.multiple at 0x000001C08002EAC0> <class 'function'>
print(double(3))  # 6
print(triple(3))  # 9


# 演示一个极简单的案例

def dec(f):
    pass


@dec
def double(x):
    return x * 2


# 完全等价
double = dec(double)  # 与上面的写法完全等价

# note 总结:在一个函数上做装饰器,等价于装饰器调用这个函数



import time


def timeit(f):
    def wrapper(x):
        start = time.time()
        ret = f(x)  # 被传入的函数
        print(time.time() - start)
        return ret

    return wrapper


@timeit
def my_func(x):
    time.sleep(x)


my_func(3)


# 装饰器的一般写法(闭包写法)
# 定义闭包
# def outer(fun):
#     def inner():
#         print("我要睡觉了")
#         fun()
#         print("我要起床了")
#
#     return inner
#
#
# 定义目标函数
# def sleep():
#     import random
#     import time
#     print(f"睡眠中....")
#     time.sleep(random.randint(1, 5))

# fn = outer(sleep)
# fn()

# 装饰器的快捷写法(语法糖)    使用@outer定义在目标函数之上,使用 @ 关键字直接调用外部的闭包函数
def outer(fun):
    def inner():
        print("我要睡觉了")
        fun()
        print("我要起床了")

    return inner


@outer  # 关键字调用闭包函数,相当于把 sleep这个函数作为参数传入了outer()这个函数,和上面的写法完全等价
def sleep():
    import random
    import time
    print(f"睡眠中....")
    time.sleep(random.randint(1, 5))


sleep()


# 定义一个装饰器,用来接收传入的函数

def math_deco(f):
    # 要执行的主体部分
    print('人类真聪明,会计算两数之和')

    # 所传入的函数(被装饰的函数传入的部分)执行的部分
    def wrapper(*args):
        ret = f(*args)
        print(f'两数之和的结果为:{ret}')
        return ret

    return wrapper


@math_deco
def hummer(x, y):
    return (x + y)


hummer(3, 3)


# 带参数的装饰器
# 定义一个装饰器

# @timeit(10)
# def dobule(x):
#     return x * 2
#
#
# # 完全等价上面
# dobule = timeit(10)(double)
# note 装饰器带参数
# 案例演示:
def timeit(itration):
    def inner(f):
        def wrapper(*args, **kwargs):
            start = time.time()
            for _ in range(itration):
                ret = f(*args, **kwargs)
            print(time.time() - start)
            return ret

        return wrapper

    return inner


@timeit(3)
def say_hi(x):
    print('hi',x)
say_hi('lila')
#会执行三次 hi lila

