num = 5
# 通过键盘输入获取猜想的数字，通过多次if 和 elif的组合进行猜想比较
if int(input('请猜猜数字是多少?')) == num:
    print('答案是:%d运气真好第一次就猜对了' % num)
elif int(input('对不起猜错了,请重新输入你的数字')) == num:
    print(f"恭喜第二次你猜对了,正确答案是{num}")
elif int(input('对不起猜错了,请重新输入你的数字')) == num:
    print('恭喜你猜对了')
else:
    print('对不起,机会已经用完了')