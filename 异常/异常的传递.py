"""
异常具有传递性
"""


def func01():
    1 / 0
    print("这是func01")


def func02():
    func01()
    print("这是func02")


def main():
    try:
        func02()
    except Exception as e:
        print(e)


main()  # 运行 main 会打印出报错内容

