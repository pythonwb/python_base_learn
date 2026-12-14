# 局部变量'

def fun_a(x):
    num = 100
    return x + num


print(fun_a(88))
# print(num) #报错,显示num 未被定义


# 全局变量
num = 100


def fun_b(x):
    return x + num


print(fun_b(8))
print(num)  # 正常访问


# 在函数内部修改全局变量

def fun_c(x):
    num = 8  # 此处对全局变量进行修改,将全局变量100,改为8,但是只在此作用域内生效
    return x + num


print(fun_c(8))
print(num)


# 使用 global 关键字进行声明:,将局部变量声明为全局变量
def fun_d(x):
    # 关键字 global 进行声明
    global num # 设置内部变量为全局变量
    num = 999
    return x + num


print(fun_d(9))
print(num)
