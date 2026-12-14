# python 内置模块 collections 提供的deque类型是一个双向队列,它能带来比列表更好的操作性能,相对于列表实现的队列,deque有着更低的时间复杂度和空间复杂度,,既可以表示队列也可以表示栈

from collections import deque

# 创建一个队列,长度为4
d = deque('abc', maxlen=4)
print(d)  # deque(['a', 'b', 'c'], maxlen=4)

# 从左端插入0
d.extendleft('0')  # expandleft 插入的对象一定要是可迭代的 要是写成 d.extendleft(0) 插入的是整数就会报错
# 追加
d.appendleft(
    1)  # append 方法可以为整数, 输出结果为: deque([1, '0', 'a', 'b'], maxlen=4),发现"c"已经消失了,因为队列的最大长度被限制为4,如果插入后的队列整体长度符合就会保留,否则就会顺延
print(d)
# 队列长度
print(d.maxlen)  # 4
# 统计元素出现的个数
print(d.count('a'))  # 1
# 追加一个 a 再次进行统计
d.append('a')
print(d)  # deque(['0', 'a', 'b', 'a'], maxlen=4)
print(d.count('a'))  # 2
# 在左端增加一个序列
d.extendleft(['x', 'y'])  # 左端增加时元素的顺序会被反过来,本质上为先增加x,再增加y
print(d)  # deque(['y', 'x', '0', 'a'], maxlen=4)
print(d)
# 右边增加
d.extend(['w', 'z'])  # 顺序保持一致
print(d)  # deque(['0', 'a', 'w', 'z'], maxlen=4)

# 返回值的第一个索引,未找到会引发ValueError
print(d.index('a', 0, 4))  # 1 , 在0到4的区间查找'a',,右区间为开区间
print(d.index('0', 0, 4))  # 0
# print(d.index('w',0,2)) # 0  # ValueError: 'w' is not in deque

# 在指定位置插入指定元素
# 如果插入后会导致长度超过maxlen,就会引发IndexError
# d.insert(2,"K") # IndexError: deque already at its maximum size
print(d)
# 移除最右边的元素并返回
print(d.pop())  # z
print(d)  # deque(['0', 'a', 'w'], maxlen=4)
# 移除最左边的元素并返回
print(d.popleft())  # 0
print(d)  # deque(['a', 'w'], maxlen=4)
# 移除第一个找到的指定值
d.remove('a')
print(d)  # deque(['w'], maxlen=4)
# 将两个队列进行拼接
d = d + deque(['y', 'z'])
print(d)  # deque(['w', 'y', 'z'], maxlen=4)
# 通过索引查找值
print(d[0])  # w
print(d[-1])  # z
# 向右循环移动n 步
d.rotate(2)
print(d)  # deque(['y', 'z', 'w'], maxlen=4)
# 清空队列
d.clear()
print(d)  # deque([], maxlen=4)
print(len(d))

d2 = deque()
d2.append(('a', 'b', 0))
d2.append(('c', 'd', 1))
print(d2)

print(d2.popleft())

# 遍历队列
queue = deque([1, 2, 3, 4, 5])

for element in queue:
    print(element)

from collections import deque

queue = deque([1, 2, 3, 4, 5])
print('**'*10)
while queue:
    element = queue.popleft()
    print(element)
    print(queue)
