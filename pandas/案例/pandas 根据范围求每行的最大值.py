import pandas as pd
import random

r = range(20)
random.seed(111)

df = pd.DataFrame({'a': random.choices(r, k=6),
                   'b': random.choices(r, k=6)},
                  index=[f'col_{i}' for i in range(1, 7)]
                  ).T
print(df)
'''
   col_1  col_2  col_3  col_4  col_5  col_6
a     16      4     18      9      7     12
b      3      3      8      4     13      8

'''
max_scope = {'a': [1, 2, 4], 'b': [3, 2, 6]}
print(max_scope)
# {'a': [1, 2, 4], 'b': [3, 2, 6]}

# 这个字典限定了我们每行要计算的列后缀范围，
# 需要计算这些范围的最大值，在原数据上增加这些范围的最大值数字，同时标明范围。最终结果即
'''
   col_1  col_2  col_3  col_4  col_5  col_6      scope  _max
a     16      4     18      9      7     12  [1, 2, 4]    16
b      3      3      8      4     13      8  [3, 2, 6]     8
'''
# 由于范围与列名关联，我们需要先将列转换为后缀数字用于计算，接着用 apply() 按行取范围数据再求得最终的最大值。
# 修改列名值
df.rename(columns=lambda x: int(x.replace('col_', '')))
df2 = df.rename(columns=lambda x: int(x.replace('col_', '')))
print(df2)
'''
    1  2   3  4   5   6
a  16  4  18  9   7  12
b   3  3   8  4  13   8
'''
# 步骤分解
df2 = df2.apply(lambda x: x.loc[max_scope[x.name]], axis=1)  # x.name x (series的索引) 刚好为字典的键,这样便获取了loc所需要取的列的列名
print(df2)
'''
      1    2    3    4    6
a  16.0  4.0  NaN  9.0  NaN
b   NaN  3.0  8.0  NaN  8.0
'''
col = (
    df.rename(columns=lambda x: int(x.replace('col_', '')))
    .apply(lambda x: x.loc[max_scope[x.name]].max(), axis=1)
)
col2 = df.rename(columns=lambda x: int(x.replace('col_', ''))).apply(lambda x: x.loc[max_scope[x.name]].max(), axis=1)


print(col2)
'''
      1    2    3    4    6
a  16.0  4.0  NaN  9.0  NaN
b   NaN  3.0  8.0  NaN  8.0
'''
res_df = df.assign(scope=max_scope.values(), max_=col2)
res_d2 = df.assign(scope=max_scope.values(), max_=col)
print(res_d2)
print(res_df)

# 观察发现col 和col2 的写法是一样的
'''
这两段代码的区别在于变量`col`和`col2`的赋值方式。让我来解释一下：

1. `col = ( ... )`：在这种赋值方式下，整个表达式被括号括起来，这样可以确保`col`变量接收的是整个表达式的结果。这种写法可以提高代码的可读性，尤其是在复杂的表达式中，可以清晰地表达出赋值的内容。

2. `col2 = ...`：在这种赋值方式下，整个表达式没有被括号括起来，直接将表达式的结果赋值给`col2`变量。这种写法在简单的情况下可能更为简洁，但在复杂的表达式中可能会降低代码的可读性。

实际上，这两种赋值方式在功能上是等价的，都会执行相同的操作并将结果赋值给相应的变量。它们的区别主要在于代码风格和可读性上。

总之，这两段代码的区别在于赋值方式的不同，对于代码的功能和结果并没有影响。希望这个解释能够帮助你理解这两段代码的区别。如果你有任何其他问题或者需要进一步的解释，请随时告诉我。
'''
a ='false'
b= False
if a:
    print("条件a判断为真")

if b:
    print('条件b判断为真')
