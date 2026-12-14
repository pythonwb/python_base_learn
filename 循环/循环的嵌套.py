"""
演示while循环的嵌套使用
"""

# 外层：表白100天的控制
# 内层：每天的表白都送10只玫瑰花的控制
i = 0
while i <= 100:
    print(f"这是第{i}天准备向小美表白")
    j = 1
    while j <= 10:
        print(f"送小美第{j}支玫瑰花")
        j += 1
    print("小美，我喜欢你")
    i += 1
print("第%s天表白成功啦!" % (i-1))


'''演示for循环的嵌套使用'''
for i in range(1,101):
    print(f"这是第{i}天,准备向小美表白")
    for j in range(1,11):
        print(f"送小美第{j}只玫瑰花")
    print('小美,我喜欢你')
print(f"第{i}天表白成功了")

