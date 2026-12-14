"""
演示数据容器字典的定义
"""
# 字典的创建
# 使用dict函数
suit_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)
print(suit_values) # {'spades': 3, 'hearts': 2, 'diamonds': 1, 'clubs': 0}

# 自定义字典
my_dict1 = {"王力鸿": 99, "周杰伦": 88, "林俊节": 77}

# 定义空字典
my_dict2 = {}
my_dict3 = dict()
print(f"字典一的内容是{my_dict1},类型是{type(my_dict1)}")
print(f"字典一的内容是{my_dict2},类型是{type(my_dict2)}")
print(f"字典一的内容是{my_dict2},类型是{type(my_dict2)}")

# 定义重复key的字典
my_dict4 = {'王力宏': 99, '周杰伦': 77, '王力宏': 88}  # 后面的key会覆盖此前的key
print(my_dict4)

# 从字典中基于key 获取值
print("从字典中取值")
# 字典key,values ,items 方法
print(my_dict1.keys())
print(my_dict1.values())
print(my_dict1.items())
print(my_dict1['周杰伦'])
print("从字典中取值")
# note get 方法是比较常用的方法,当key 不存在时报错,影响程序的运行,我们可以指定当访问的key不存在时,返回默认的指定值
print(my_dict1.get('王力宏', '不存在'))  # 默认

for key, value in my_dict1.items():
    print(key)
    print(value)

# 查看字典的元素个数
print(f"字典一的元素数量为:{len(my_dict1)}")
# 字典的嵌套

stu_score_dict = {
    '张三': {'地址': '番禺', '分数': 99},
    '李四': {'地址': '天河', '分数': 88},
    '王五': {'地址': '海珠', '分数': 77}
}
print(stu_score_dict)
# 从嵌套字典中获取数据
# 查看张三的居住地址

print(stu_score_dict['张三']['地址'])

print("这是虚假的分割线: \n%s" % ('-' * 100))

# 字典的增删改查
# 增加元素
my_dict1['张杰'] = 99  # 增加张杰
print(my_dict1)
# 删除元素
my_dict1.pop('周杰伦')  # 删除周杰伦
print(my_dict1)
# 清空元素, clear
my_dict1.clear()
# 修改 王力鸿
my_dict1['王力鸿'] = 8888
print(my_dict1)

# 字典推导式
s = 'to be or not to be'
# 拆分为单词列表
l = s.split()  # ['to', 'be', 'or', 'not', 'to', 'be']
print(l)
# 定义一个空字典
s_dict = {}
# 对单词列表进行迭代,对项的值加一
for i in s.split():
    s_dict[i] = s_dict.get(i, 0) + 1

print(s_dict, type(s_dict))  # {'to': 2, 'be': 2, 'or': 1, 'not': 1}
# 字典推导式直接完成
s_dict = {}
result = {i: s.split().count(i) for i in s.split()}  # 这里重复的元素(to,be)其实迭代了两次,只是后面迭代的键值对覆盖了前面的进行了更新
print(result)  # {'to': 2, 'be': 2, 'or': 1, 'not': 1}

# 设置结合减少迭代
print(set(s.split()))
result = {i: s.split().count(i) for i in set(s.split())}
print(result)

# 后面的for  循环本质上是取出迭代的元素,实质还是对前面的列表进行count计数
stu_score_dict = {
    '张三': {'地址': '番禺', '分数': 99},
    '李四': {'地址': '天河', '分数': 88},
    '王五': {'地址': '海珠', '分数': 77}
}
print(stu_score_dict)
print(stu_score_dict.get('张三', []))

print("*" * 88)
# note 字典的相关方法

# update 方法
'''
Python内置字典对象的update()方法将新的键值对添加到原字典中，如果键已存在，则会更新值。
update()是一个原地操作，集合类型也支持此方法。
update()不传值时无操作；如果传入的是一个字典，对已有键进行更新，添加没有的键；如果传入的是成对元组组成的序列，将成对的元组分别视为键和值；
如果传入的是关键字参数，将关键字视为键、取值视为值。这几个方法可以混用
'''
d = {'a': 1, 'b': 2}
d2 = {'b': 3, 'd': 4}

d.update(d2)  # 传入字典
print(d)  # {'a': 1, 'b': 3, 'd': 4}
d.update(b=3, d=8)  # 关键字参数
d.update([('a', 5), ('b', 4)])  # 成对元组序列 下同
d.update((('a', 6), ('b', 8)))  # 成对元组序列 下同
d.update({('a', 6), ('b', 8)})

# 字典的集合操作
'''
字典和键视图支持集合中的求并集操作，运算形式为d|other，还支持它的原地操作版本d|=other。
并集操作会将两个字典（映射类型）合并，当有相同的键时，other中的键优先，它对应的值会覆盖左边字典中相同键的值
'''
d1 = {'a': 1, 'b': 2}
d2 = {'b': 3, 'd': 4}

print(d1 | d2)  # {'a': 1, 'b': 3, 'd': 4} d2 中的 b 优先

# 字典的视图之间可以进行交、差、并、对称差等集合操作，示例如下：

# 交集
d1.keys() & d2.keys()
# {'b'}

#


print("*" * 88)

# 在Python中，字典是一种无序的数据结构，因此在遍历字典时，每次变量的键顺序并不一定是一致的。这是因为字典是通过哈希表实现的，它不会保持键值对的插入顺序。
#
# 然而，从Python 3.7开始，字典的实现方式发生了变化，字典会记住元素插入的顺序。这意味着在Python 3.7及以上版本中，遍历字典时每次变量的键顺序通常会保持一致，即按照插入顺序进行遍历。

# 但是，为了编写更具可移植性的代码，建议不要依赖于字典的遍历顺序。如果需要按照特定顺序遍历字典的键或值，可以使用`collections`模块中的`OrderedDict`类，它可以保持插入顺序。

# 下面是一个示例，演示了如何使用`OrderedDict`来保持字典的遍历顺序：


from collections import OrderedDict

# 创建一个有序字典
ordered_dict = OrderedDict([('a', 1), ('b', 2), ('c', 3)])

# 遍历有序字典
for key, value in ordered_dict.items():
    print(key, value)
# ```
#
# 总之，虽然在Python 3.7及以上版本中，字典的遍历顺序通常会保持一致，但为了代码的可移植性，最好不要依赖于字典的遍历顺序，而是使用`OrderedDict`来保持顺序。

# 将无序字典变为有序字典
from collections import OrderedDict

# 创建一个普通字典
normal_dict = {'b': 2, 'a': 1, 'c': 3}

# 将普通字典转换为有序字典
ordered_dict = OrderedDict(normal_dict)

# 遍历有序字典
for key, value in ordered_dict.items():
    print(key, value)

# 打印有序字典
print(ordered_dict)
for k, v in ordered_dict.items():
    print(k, v)

print(type(ordered_dict.keys()))
print(ordered_dict.keys())

# 在Python中，`get` 是字典（`dict`）对象的一个方法，用于从字典中获取指定键（key）对应的值。它的用法非常灵活，尤其在处理可能不存在的键时非常方便。以下是 `get` 方法的详细用法：
#
# ### 语法
# `dict.get(key, default=None)`
#
# - **`key`**：要查找的键。
# - **`default`**：可选参数，如果键不存在时返回的默认值，默认为 `None`。

### 功能
# 1. **获取键对应的值**：
#    如果键存在于字典中，`get` 方法会返回该键对应的值。
#    ```python
my_dict = {'a': 1, 'b': 2, 'c': 3}
value = my_dict.get('b')
print(value)  # 输出：2

# 2. **处理键不存在的情况**：
# 如果键不存在，`get` 方法不会抛出 `KeyError` 异常，而是返回 `default` 参数指定的值（默认为 `None`）。

my_dict = {'a': 1, 'b': 2, 'c': 3}
value = my_dict.get('d')  # 键 'd' 不存在
print(value)  # 输出：None

# 3. **指定默认值**：
#    可以通过 `default` 参数指定键不存在时返回的值。
#    ```python
my_dict = {'a': 1, 'b': 2, 'c': 3}
value = my_dict.get('d', 'Not Found')  # 键 'd' 不存在，返回默认值
print(value)  # 输出：Not Found
# ```

### 使用场景
# 1. **避免 `KeyError`**：
#    当不确定字典中是否存在某个键时，使用 `get` 方法可以避免程序因 `KeyError` 而崩溃。
#    ```python
my_dict = {'a': 1, 'b': 2}
value = my_dict.get('c', 0)  # 避免 KeyError，返回默认值 0
print(value)

# 2. **简化代码逻辑**：
#    使用 `get` 方法可以减少对键存在性的检查，使代码更简洁。
#    ```python
#    # 使用 get 方法
value = my_dict.get('key', 'default_value')

# 不使用 get 方法
if 'key' in my_dict:

    value = my_dict['key']
else:
    value = 'default_value'

# 3. **在循环中使用**：
#    在处理字典时，`get` 方法可以方便地处理缺失的键。
#    ```python
my_dict = {'a': 1, 'b': 2}
keys = ['a', 'b', 'c', 'd']
for key in keys:
    value = my_dict.get(key, 'Unknown')
    print(f"{key}: {value}")

# ### 注意事项
# - 如果字典的键确实存在，`get` 方法的性能与直接通过键访问（`my_dict[key]`）是相同的。
# - 如果需要检查键是否存在，但不需要获取值，可以使用 `in` 关键字，例如：`if key in my_dict`。
#
# 总之，`get` 方法是字典操作中非常实用的一个工具，尤其在处理不确定性的键时，能够有效提高代码的健壮性和可读性。
