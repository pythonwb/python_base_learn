'''演示None'''


# 主动返回  None 的函数
def say_hi():
    print('你好呀')


result = say_hi()
print(f"无返回值函数,返回的内容是{result}")
print(f"无返回值函数,返回的内容是类型是{type(result)}")

# None 用于 if 判断
def check_age (age) :
    if age > 18 :
        return "Success"
    else:
        return None


result = check_age(56)
if not result:
    # 进入if表示result 是None 值,表示 False
    print('未成年')
else:
    print('恭喜你成年了')

# None 用于声明无初始值的变量


