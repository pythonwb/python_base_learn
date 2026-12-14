import pandas as pd

# 读取Excel文件，使用索引和列名
df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\判断后新增列案例数据.xlsx',
                   usecols=[0, 1, 2, 3])
print(df)

# 新增一列'结果'，初始值为空格
df['结果'] = " "

# # 遍历三列数据进行判断并赋值给'结果'
# for index, row in df.iterrows():
#     for col in df.columns[1:-1]:
#         # 判断row[col]是否大于0，并且不是空值
#         if row[col] > 0 and pd.notna(row[col]):
#             # 将row[col]赋值给'结果'
#             df.loc[index, '结果'] = row[col]
#             # 跳出循环
#             break

df['结果'] = df.iloc[:, 1:-1].mask(~df.iloc[:, 1:-1].gt(0, axis=1)).bfill(axis=1).iloc[:, 0]
# 下面为拆解步骤
s = df.iloc[:, 1:-1].mask(~df.iloc[:, 1:-1].gt(0, axis=1))  # 先切出需要的列,然后将除去第一列的其他列中小于等于0 的填充为NAN
s2 = s.bfill(axis=1)  # 然后向左进行填充,这样就能保证第一列全部存在数据
print(s)
print(s2)
# 上面代码思路:先切出需要的列,然后将除去第一列的其他列中小于等于0 的填充为NAN,然后向左进行填充,这样就能保证第一列全部存在数据,然后再切出第一列复制给"结果"列
print(df)
# `gt`是Pandas中的一个方法，用于比较DataFrame或Series中的元素是否大于指定的值。具体来说，`gt`是"greater than"的缩写，表示大于的意思。
#
# 在Pandas中，`gt`方法的使用格式为`DataFrame.gt(value)`或`Series.gt(value)`，其中`value`可以是一个标量值，也可以是另一个DataFrame或Series。`gt`方法返回一个布尔类型的DataFrame或Series，其中元素的值为True或False，表示对应位置的元素是否大于指定的值。
#
# 例如，对于一个Series `s`，我们可以使用`s.gt(5)`来判断Series中的每个元素是否大于5，返回一个布尔类型的Series，表示每个元素是否大于5。
#
# 在上面提到的代码中，`df.iloc[:,1:-1].gt(0,axis=1)`就是使用`gt`方法来判断DataFrame中除第一列和最后一列之外的所有元素是否大于0，返回一个布尔类型的DataFrame，表示每个元素是否大于0。
#
# 希望这个解释能够帮助你理解`gt`方法的作用。如果你还有其他问题，也欢迎随时向我提问。
