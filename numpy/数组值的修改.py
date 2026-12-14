import numpy as np

t = np.arange(0, 24).reshape(4, 6)
print(t)

# 按照位置赋值
# t[:, :3]=0 # 将前三列替换为0
# print(t)

# 按照条件赋值
# 将小于10的值替换为9
t2 = np.where(t < 10, 9, t)
print(t2)
print("-"*50)
print(t < 10)
print("-"*50)
t[t < 10] = 3  # 对小于10的进行赋值
print(t)
print("-"*50)
print(t[t>20])
print("-"*50)
t2 = np.where(t < 10, 9, 100) # 将小于10的替换为9,大于10 的替换为100
print(t2)

