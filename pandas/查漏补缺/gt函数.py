"""
定义与用法
gt() 方法比较 DataFrame 中的每个值，以检查其是否大于指定值或来自指定 DataFrame 对象的值，
并为每个比较返回布尔值为 True/False 的 DataFrame。
"""
import pandas as pd
df = pd.DataFrame([[10, 12, 2], [3, 4, 7]])
print(df)
print(df.gt(7))