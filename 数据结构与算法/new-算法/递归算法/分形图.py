import turtle


# 基础包展示
# t = turtle.Turtle()
#
# # 作图开始
# t.forward(100)
#
# # 作图结束
# turtle.done()

# 画一个正方形
# t = turtle.Turtle()
# for i in range(4):
#     t.forward(100)
#     t.right(90)
#
#
# turtle.done()


# 画一个螺旋线

# t = turtle.Turtle()
# def drawSpiral(t,line):
#     if line > 0:  # 小于0就退出递归
#         t.forward(line)
#         t.right(90)
#         drawSpiral(t,line - 5)  # 每次递归减去5单位长度
#
#
#
# drawSpiral(t,1000)
# turtle.done()


# 画一棵分形树
def tree(branch_len):
    if branch_len > 5:
        # 树干太短不画，即递归结束条件
        t.forward(branch_len)  # 画树干
        t.right(20)  # 右倾斜20度
        tree(branch_len - 15)
        # 递归调用，画右边的小树，树干减15
        t.left(40)  # 向左回40度，即左倾斜20度
        tree(branch_len - 15)  # 递归调用，画左边的小树，树干减15
        t.right(20)  # 向右回20度，即回正
        # 海龟退回原位置
        t.backward(branch_len)


t = turtle.Turtle()
t.left(90)
tree(75)
