"""
非单例演示
"""


class Strtool():
    pass


s1 = Strtool()
s2 = Strtool()

print(s1)  # 两个内存地址不一致
print(s2)
