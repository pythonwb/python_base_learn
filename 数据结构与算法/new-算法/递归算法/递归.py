
def func(x):
    if x>0:
        func(x-1)
        print(x)

func(3)

def func2(x):
    if x>0:
        print(x)
        func2(x-1)

func2(3)


# 计算阶乘
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)




# 汉若塔问题
def hanoi(n,a,b,c):
    if n>0:
        hanoi(n-1,a,c,b)
        print("从 %s 移动到 %s " %(a,c))
        hanoi(n-1,b,a,c)

hanoi(99,'A','B','C')