"""
示例 1：
https://leetcode.cn/problems/rearrange-products-table/description/?envType=study-plan-v2&envId=30-days-of-pandas&lang=pythondata
输入：
Products table:
+------------+--------+--------+--------+
| product_id | store1 | store2 | store3 |
+------------+--------+--------+--------+
| 0          | 95     | 100    | 105    |
| 1          | 70     | null   | 80     |
+------------+--------+--------+--------+
输出：
+------------+--------+-------+
| product_id | store  | price |
+------------+--------+-------+
| 0          | store1 | 95    |
| 0          | store2 | 100   |
| 0          | store3 | 105   |
| 1          | store1 | 70    |
| 1          | store3 | 80    |
+------------+--------+-------+
"""
import pandas as pd
import numpy as np
df = pd.DataFrame({'product_id':['0','1'],'store1':['95','70'],'store2':['100',np.nan],'store3':['105','80']})

print(df)
# 方法一,逆透视
df_melt = df.melt(id_vars='product_id',var_name='store',value_name='price')
print(df_melt)
df =df_melt[~(df_melt['store']=='store1')]
print(df)
print(df_melt.dropna(subset='price',axis=0))

# # 方法二 ,数据堆叠的犯法将数据堆叠到一列上
# df.set_index('product_id',inplace=True)
# df_stack = df.stack()
# print(df_stack)
# df_stack = df_stack.reset_index() # 原始的索引列替换为一个新的整数索引列，并将原始索引作为一个名为"原来索引名称"的列添加到DataFrame中。原始索引列不会被删除，而是变成了DataFrame的一部分。
# # df_stack.reset_index(inplace=True),这种写法不会保留原始的索引列
# print(df_stack)


