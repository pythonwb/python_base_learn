'''
演示案例
'''


# 关键字参数,通过"键 = 值"的方式进行传递
# 作用:可以让函数更加清晰,使用,同时清除了参数的顺序需求
def user_info(name, age, gender):
    print(f"{name}的年龄是{age},性别为{gender}")


# 关键字传参
user_info(age=18, name='mike', gender='male')  # 对参数位置没有要求

# 可以和位置参数混用
user_info("王阳明", age=999, gender='男性')


#  注意混合使用时,位置参数要在关键字参数之前,关键字参数没有位置要求

#  缺(省略)参数
def user_info(name, age, gender='男'):  # 默认值的参数设置时,最后一个位置一定要为默认值
    print(f"{name}的年龄是{age},性别为{gender}")


user_info('景甜', 88)  # 不传入参数,默认为男
user_info('小甜甜', 14, gender='女')  # 修改默认参数


# 不定长参数:也叫可变参数,用于不确定调用时会传递多少个参数(不传参也可以)的场景
# 作用:调用函数不确定参数个数时,可以使用不定长参数

# 不定长参数类型:
# 位置参数
# 关键字传递

# note 不定长参数--位置不定长,* 号
# 不定长定义的形式参数,以元组的方式存在,接受不定长参数的传入,参数长度没有固定长度限制
def user_info(*args):
    print(f"*args的参数类型是{type(args)},内容是{args}")


user_info('猪八戒', 99, '男')
user_info('猪八戒', 99, '男', '高老庄')


# 不定长--关键字不定长,**号,key-word,以关键字的形式传入参数,没有固定长度限制
def user_info(**kwargs):
    print(f"**args的参数类型是{type(kwargs)},内容是{kwargs}")


user_info(name='猪八戒', age=89999, gender='男', adress='高老庄')  # 以字典键值对的形式存在
user_info(name='猪八戒', age=89999, gender='男', adress='高老庄', 爱好='好色')  # 演示再加一个参数
