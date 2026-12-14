"""
pandas.Series( data, index, dtype, name, copy)
参数说明：

data：一组数据(ndarray 类型)。

index：数据索引标签，如果不指定，默认从 0 开始。

dtype：数据类型，默认会自己判断。

name：设置名称。

copy：拷贝数据，默认为 False。
"""

import pandas as pd

# Series 是一组带有标签的一维数组
s = pd.Series([1, 2, 3, 4, 5])
print(s)
print(type(s))

#  Series 对象主要由Data,索引,Name组成
# 通过列表创建
s1 = pd.Series([1, 2, 3, 4, 5], index=list('adcde'), name='整数')
print(s1)

# 通过字典创建
name_dict = {'张三': 13, '李四': 18, '王五': 88, '赵六': 99999}
print(name_dict)
s2 = pd.Series(data=name_dict, index=name_dict.keys())
print(s2)
print(f"s2的测试:{s2=='李四'},{ s2[s2==18].index}")

# Series 的切片
# 取张三的年龄
print(s2[0])
print(s2['张三'])

# 取前两行的数据
print(s2[0:2])
# 取第一个到最后一个间隔2
print(s2[0::2])

# 布尔切片
#  选取年龄大于100的
print(s2[s2 > 100])

# Series 的索引与值
for index in s2.index:
    print(index)

# Series的值
print(f"s2的值是{s2.values},数据类型是{type(s2.values)}")  # 数据类型是一个数组

# Series的where方法
print(s2.where(s2 > 99))  # 不满足的会显示为Nan

print(s2.where(s2 > 18, 888))

# Series 的 mask 方法,与where方法相反
print(s2.mask(s2 > 18, 888))
import pandas as pd

# 创建一个示例Series
s = pd.Series([10, 20, 30, 40], index=['A', 'B', 'C', 'D'])

# 已知值为30，找到其对应的索引
index_value = s[s == 30].index[0]

print(index_value)
