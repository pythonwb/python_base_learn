def str_reverse(s):
    """
    将传入的字符创进行反转
    :param s: 表示要传入的字符串对象
    :return: 反转后的结果
    """
    return s[::-1]


def substr(s, x, y, z=1):
    """
    对字符串进行切边处理
    :param s: 传入的字符串对象
    :param x: 切片的起始位置
    :param y: 结束位置
    :param z: 切片的步长,默认为1
    :return: 返回的切片结果
    """
    return s[x:y:z]
