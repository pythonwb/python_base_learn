"""
在函数嵌套的前提下，内部函数使用了外部函数的变量，并且外部函数返回了内部函数，我们把这个使用外部函数变量的内部函数称为闭包
将内层函数作为外层函数的返回结果,因此内层函数就是闭包函数
"""


# 简单的闭包演示

def out(log):
    def inner(msg):
        print(f"{log}<{msg}>{log}")

    return inner


fn1 = out('好水')  # 返回inner函数
print(type(fn1))
fn1('纯净水')  # 好水<纯净水>好水

fn2 = out('好山')
fn2('泰山')  # 好山<泰山>好山


# 高级闭包
# 在内部函数修改外部函数的值]

def out(num1):
    def inner(num2):
        nonlocal num1  # 使用nonlocal关键字进行修改
        num1 += num2
        print(num1)

    return inner


fu1 = out(10)
fu1(90)
fu1(90)
fu1(90)


# ATM 取钱案例闭包
def act(num, deposit=True):
    def trade(money):
        nonlocal num
        nonlocal deposit
        if deposit:
            num += money
            print(f"存款成功,当前余额为{num}")
        else:
            num -= money
            print(f"取款成功当前余额为{num}")
    return trade


# t1 = act(10000, False)    
t1 = act(10000, True)
t1(1000)
t1(1000)
t1(2000)
t1(2000)
t1(2000)
t1(999)
