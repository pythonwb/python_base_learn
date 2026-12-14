from 栈 import Stack


# 编写一个函数将十进制转换为二进制

def transform(number: int):
    s = Stack()
    while number > 0:
        # 将数字除2进行取模得到余数
        remainder = number % 2
        # 获取整除后的数字
        number = number // 2
        # 入栈
        s.push(remainder)
    # 后进先出
    binstring = ""
    while not s.isEmpty():
        binstring = binstring + str(s.pop())
    return binstring


if __name__ == '__main__':
    print(transform(35)) #  100011
