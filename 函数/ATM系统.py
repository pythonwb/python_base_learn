# 综合案例使用
star_money = 5000000  # 定义一个初始金额
name = None

# 要求客户输入姓名
name = input('请输入您的姓名')


def welcome_():
    print('查询余额 \t[输入1]')
    print('存款 \t[输入2]')
    print('取款 \t[输入3]')
    print('退出 \t[输入4]')
    return int(input('请输入您的选择:'))


# 查询函数
def inqure():
    print(f"{'-' * 20}查询余额 {'-' * 20}\n {name},您好。您的当前余额为:{star_money}元")


# 存款函数
def deposit():
    de_money = int(input('请放入需要存钱的金额:'))
    print(f"{'-' * 20}存款 {'-' * 20}")
    print(f"存取成功,当前余额为{star_money + de_money}")


# 取钱函数
def with_draw():
    while True:
        draw_money = int(input('请放入需要取钱的金额:'))
        print(f"{'-' * 20}取款 {'-' * 20}")
        if draw_money <= star_money:
            print(f"取钱成功,当前余额为{star_money - draw_money}")
            break
        else:
            print('对不起,余额不足,请重新输入')


def bank():
    print(f"{'-' * 10}主菜单{'-' * 10}\n {name},你好。欢迎使用Python银行ATM系统:")
    while True:
        num = welcome_()
        if num == 1:
            inqure()
            continue
        elif num == 2:
            deposit()
            continue
        elif num == 3:
            with_draw()
            continue
        elif num == 4:
            print("退出成功,欢迎再次使用")
            break
        else:
            print('请重新输入')


bank()
