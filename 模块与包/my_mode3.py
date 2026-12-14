def my_add(x, y):
    return print(x+y)


# 使用 if __name__ == '__main__':内部调试函数外部不会被执行,输入 main 会自动显示
if __name__ == '__main__':
    my_add(1,4)
