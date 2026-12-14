# 1. 构建一个随机的数字变量
import random

num = random.randint(1, 10)
print(num)

# guess_num = int(input("输入你要猜测的数字："))

# 2. 通过if判断语句进行数字的猜测
'''
for i in range(1, 4):
    guess_num = int(input("输入你要猜测的数字："))
    if i <= 3:
        if guess_num == num:
            print('恭喜你第 %s次猜对了猜对了' % i)
            break
        else:
            if guess_num < num:
                print("你猜测的数字小了")
            else:
                print("你猜测的数字大了")
else:
    print('对不起,三次机会已经使用完了')
'''
for i in range(0,3):
    if i<=3 :
        print(f"第{i}次循环")
else:
    print('循环超出界限')