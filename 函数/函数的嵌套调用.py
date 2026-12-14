def funcationa() :
    print('人生苦短')

def funcationb ():
    # 在函数b 中调用函数a
    funcationa()
    print('我用python')

funcationb()

# 定义一个函数接受另外一个函数作为参数传入
def test_func (compute):
    result = compute(1,2)
    print(f'compute的类型是{type(compute)}')
    print(f'计算的结果是{result}')


# 定义一个计算逻辑的函数compute,作为参数准备传入
def compute (x,y):
    return x+y

# 调用,并传入函数
test_func(compute)