import pandas as pd
import numpy as np

df = pd.read_excel(r"C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\业绩表.xlsx", index_col='姓名',dtype={'姓名':str})[0:-4]

result = []
# 对所有值进行向量化运算
cumulative = df.iloc[:, 1:].cumsum(axis=1)
condition = cumulative > 1000
for row_idx, row in condition.iterrows():
    # print(row_idx, row)
    for col_index, val in enumerate(row):
        # print(col_index)
        # print(val)
        if val:
            print(val)
            print(row_idx,col_index+1)
            result.append({'姓名':row_idx,
                           '月份': str(col_index + 1) + "月",
                           '累计值': cumulative.loc[row_idx, str(col_index + 1) + "月"]})
            break

result_df = pd.DataFrame(result)

print(result_df)
