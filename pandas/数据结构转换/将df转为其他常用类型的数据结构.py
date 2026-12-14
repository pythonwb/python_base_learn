# `to_dict()` 是 Pandas DataFrame 对象的一个方法，用于将 DataFrame 转换为字典形式。该方法可以接受不同的参数，以控制转换后字典的结构和内容。下面详细介绍 `to_dict()` 方法的常用参数和用法：
#
# ### 常用参数：
#
# 1. **orient**：指定字典的排列方式，常用取值包括：
#    - `'dict'`：默认值，将列名作为键，每列数据作为值，整体形成一个字典。
#    - `'list'`：将列名作为键，每列数据转换为列表，整体形成一个字典。
#    - `'records'`：将每行数据转换为一个字典，整体形成一个字典列表。
#    - `'index'`：将行索引作为键，每行数据转换为一个字典，整体形成一个字典。
#
# 2. **into**：指定字典的类型，常用取值包括：
#    - `dict`：默认值，返回标准 Python 字典。
#    - `collections.OrderedDict`：返回有序字典。
#
# 3. **columns**：指定要转换的列名，可以是列名的列表或者字符串。
#
# 4. **index**：指定是否包含行索引，默认为 `True`，如果设置为 `False`，则不包含行索引。
#
# ### 用法示例：
#

import pandas as pd

# 创建一个示例 DataFrame
data = {'A': [1, 2, 3], 'B': ['a', 'b', 'c']}
df = pd.DataFrame(data)

print(df)
'''
   A  B
0  1  a
1  2  b
2  3  c
'''
# 将 DataFrame 转换为字典，每行数据转换为一个字典
df_dict_records = df.to_dict(orient='records')
print("DataFrame 转换为字典（records）:")
print(df_dict_records)
# DataFrame 转换为字典（records）:
# [{'A': 1, 'B': 'a'}, {'A': 2, 'B': 'b'}, {'A': 3, 'B': 'c'}]

# 将 DataFrame 转换为字典，列名作为键，每列数据转换为列表
df_dict_list = df.to_dict(orient='list')
print("\nDataFrame 转换为字典（list）:")
print(df_dict_list)
# DataFrame 转换为字典（list）:
# {'A': [1, 2, 3], 'B': ['a', 'b', 'c']}


# 在上面的示例中，我们演示了如何使用 `to_dict()` 方法将 DataFrame 转换为字典，并展示了不同 `orient` 参数的效果。
# 通过灵活使用 `to_dict()` 方法的参数，可以根据需求将 DataFrame 转换为不同形式的字典数据。

# 可以看到，DataFrame中的数据被转换为了一个二维列表，每一行数据对应一个内部列表，整个DataFrame对应一个包含多个内部列表的列表。这在需要将DataFrame数据转换为列表形式时非常有用。

# 会将每一行都变为 一个一维数组
df_numpy = df.to_numpy()
print(df_numpy)
print(type(df_numpy))  # <class 'numpy.ndarray'>
