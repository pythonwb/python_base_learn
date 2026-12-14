def cal (a,b):
    return a+b

print(cal(1,2))

# 匿名函数
# 定义一个匿名函数
s = lambda a,b: a+b

print(type(s))  # <class 'function'>
print(s(5,6))  # 11


# 取出列表的值
lst  = [10,20,30,40,80]
for i  in range(len(lst)):
    # 定义一个匿名函数
    result = lambda x :x[i] # 根据索引取值,形参为x
    s = result(lst)
    print(s)



student_score =[
    {'name':'张飞','score':'88'},
    {'name':'李航','score':'58'},
    {'name':'诸葛亮','score':'78'},
    {'name':'刘备','score':'100'}

]

for i in student_score:
    student_score.sort(key=lambda x:x.get)