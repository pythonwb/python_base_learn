'''while 循环打印九九乘法表'''
# 设置格式为a*b
a = 1
while a <= 9:
    b = 1
    while b <= a:
        print(f"{a}*{b}={a * b}\t", end=" ")
        b += 1
    a += 1
    print(" ")

'''for 循环打印九九乘法表'''
for i in range(1, 10):
    # 内部第二层循环
    for j in range(1, 10):
        if j <= i:
            print(f"{i} * {j} = {i * j}\t", end=" ")
    print(" ")
