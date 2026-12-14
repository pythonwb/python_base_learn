import pandas as pd

df = pd.read_excel('../示例文件/副本求和练习题.xlsx', usecols=range(8))
print(df)


def cus_sum(s: pd.Series):
    lst = s.tolist()
    sum_result = 0
    for i in reversed(lst):
        if pd.notnull(i):
            sum_result += i
        else:
            break
    return sum_result


print(df)
df['求和'] = df.iloc[:, 1:].apply(cus_sum, axis=1)
print(df)
