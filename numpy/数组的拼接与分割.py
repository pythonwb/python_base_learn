import numpy as np

t1 = np.arange(0, 12)
t2 = np.arange(12, 24)
print(t1)
print(t2)
print("-" * 50)
# 竖直拼接  vertically
t3 = np.vstack((t1, t2))  #
print(t3)
print("-" * 50)
# 水平拼接 horizontally
t4 = np.hstack((t1, t2))
print(t4)

t = np.arange(0, 24).reshape(4, 6)
print(t)
print("-" * 50)
# 数组的行列交换,二三两行交换
t[[1, 2], :] = t[[2, 1], :]
print(t)

# 交换列
t[:, [1, 2]] = t[:, [2, 1]]
print(t)

# `np.array_split`是NumPy中的一个函数，用于将一个数组沿指定轴分割成多个子数组。
# `np.array_split`函数可以根据指定的分割方式将数组分割成几乎相等大小的子数组。

# 创建一个一维数组
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# 使用np.array_split将数组分割成3个子数组
result = np.array_split(arr, 3)

# 输出分割后的子数组
for i, sub_arr in enumerate(result):
    print(f"子数组 {i + 1}: {sub_arr}")
# ```
#
# 运行以上代码，输出结果为：
#
# ```
# 子数组 1: [1 2 3]
# 子数组 2: [4 5 6]
# 子数组 3: [7 8 9 10]
# ```

# 可以看到，`np.array_split`函数将原始数组`arr`分割成了3个子数组，每个子数组的大小尽可能保持一致。如果无法等分，则最后一个子数组可能会比其他子数组稍小。
#
# 除了指定分割的个数外，`np.array_split`函数还可以接受一个表示分割位置的索引数组作为参数，以实现更灵活的分割方式。
#
