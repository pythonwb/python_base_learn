try:
    gender = input("请输入您的性别")
    if gender not in ['男', '女']:
        raise Exception("性别只能是男或者女")  # 输出错误抛出异常
    else:
        print("您的性别是:",gender)
except Exception as e:     # 此处承接了上面抛出的异常
    print(e)                # 打印异常信息

