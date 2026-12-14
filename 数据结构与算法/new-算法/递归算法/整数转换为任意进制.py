# 将任意整数转换为任意进制

def transform(number: int, base: int):
    """

    :param number: 传入的整除
    :param base: 要转换的进制
    :return:
    """
    convert_string = "0123456789ABCDEF"
    mod=number % base
    if number < base:
        return convert_string[number]
    else:
        s = transform(number // base, base) + convert_string[number % base] # 在函数结束的时候返回调用临时存放的"栈帧"进行回溯返回的结果

        return s


if __name__ == '__main__':
    print(transform(19, 3))
