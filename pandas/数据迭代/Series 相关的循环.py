# 在Python中，与Series相关的循环和迭代有多种写法，
# Series本身是一个可迭代对象，Series df.name.values返回array结构数据可用于迭代，不过可直接对Series使用for语句来遍历它的值
# 包括使用for循环、apply方法、iteritems方法等。下面我将分别举例说明这些写法：

# 1. 使用for循环：

import pandas as pd

# 创建一个Series
s = pd.Series([1, 2, 3, 4, 5])

# 使用for循环遍历Series
for value in s:
    print(value)

# 2. 使用apply方法：
# 创建一个Series
s = pd.Series([1, 2, 3, 4, 5])

# 使用apply方法对每个元素进行操作
s = s.apply(lambda x: x * 2)
print(s)


# 3. 使用iteritems方法：

import pandas as pd

# 创建一个Series
s = pd.Series([1, 2, 3, 4, 5])

# 使用items方法遍历Series
for index, value in s.items():
    print(index, value)


