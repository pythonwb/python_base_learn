# 函数的返回结果


# note 定义一个没有返回值的函数
def calc(x, y):
    print(x + y)


calc(10, 20)  # 30

print(calc(10, 30))  # None ,返回结果为 None 因为没有定义返回值,所以打印的结果为 None

print("*" * 88)


# 使用多个变量接受多个返回值

def test():
    return 'hi', 2, '你好啊'


x, y, z = test()  # 注意位置要对应,使用逗号进行分割
print(x, y, z)


def cal(a, b):
    s = a + b
    c = a * b
    return s, c


print(cal(2, 4))

def cal2(a,b):
    s= a+b
    return  s


# 计算1+2+3
# 嵌套两层
result_cal = cal2(cal2(1,2),3)
print(result_cal) # 6
