# 定义一个变量,一百以内的随机数字
import random
num_ber = random.randint(1,100)
print(num_ber)
# 定义一个变量统计,猜测次数
count = 0
flag = True
while flag:
    guss_number = int(input('请输入你猜测的号码:'))
    count += 1
    if guss_number == num_ber :
        print(f'恭喜你第{count}次猜对了')
        flag = False
    else:
        if guss_number < num_ber :
            print('数字太小了')
        else:
            print('数字太大了')


