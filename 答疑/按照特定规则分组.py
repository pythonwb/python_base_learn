import pandas as pd
import numpy as np

df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\选取最近不为0的数值,按照日期排序再转换数据框.xlsx',usecols=range(5))
print(df)
#需求：
# 按合同号分组，

# 条件类型文本里面有：租赁费-结转项，且租赁费-结转项的固定金额有不为0的值，按开始日期排序，取最近一个固定金额不为0的记录,如果没有↓

# 条件类型文本里面有：租赁费，且租赁费的固定金额有不为0的值，按开始日期排序，取最近一个固定金额不为0的记录,如果没有↓

# 租赁费-预收，租赁费-(预收)同上,如果没有↓

# 择取，租赁费-保底金额最近一个不为0的记录

# 首先，将数据按合同号分组，并按开始日期排序
df.sort_values(by=['合同号', '开始日期'], ascending=[True, False], inplace=True)

# 按合同号分组后，定义一个函数来获取满足条件的记录
def get_latest_non_zero_record(group):
    # 条件类型文本里有“租赁费-结转项”，且固定金额不为0的记录
    condition1 = (group['条件类型文本'].str.contains('租赁费-结转项')) & (group['固定金额'] != 0)
    if condition1.any():
        return group[condition1].iloc[0]

    # 条件类型文本里有“租赁费”，且固定金额不为0的记录
    condition2 = (group['条件类型文本'] == '租赁费') & (group['固定金额'] != 0)
    if condition2.any():
        return group[condition2].iloc[0]

    # 条件类型文本里有“租赁费-预收”，或“租赁费-(预收)”同上
    condition3 = (group['条件类型文本'].str.contains('租赁费-预收|租赁费-(预收)')) & (group['固定金额'] != 0)
    if condition3.any():
        return group[condition3].iloc[0]

    # 最后，选择保底金额最近一个不为0的记录
    condition4 = (group['条件类型文本'].str.contains('租赁费')) & (group['保底金额'] != 0)
    if condition4.any():
        return group[condition4].iloc[0]

    # 如果没有满足条件的记录，则返回 None
    return None

# 应用上述函数来获取最终结果
result = df.groupby('合同号', group_keys=False).apply(get_latest_non_zero_record)

# 打印结果
print(result)
print(df.合同号)
print([df.合同号])
print(type([df.合同号]))
l =df.合同号.to_list()
print(l)
print(l[2])
# print(print([df.合同号][2])[2])

