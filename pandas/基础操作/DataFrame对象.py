import numpy as np
import pandas as pd

# Dataframe 的创建
print(np.arange(9))
print(np.arange(0, 9))
# 通过数组创建
df1 = pd.DataFrame(np.arange(1, 10).reshape(3, 3),
                   index=list('abd'),
                   columns=list('WYZ'))
print(df1)

# note 通过Series 创建
s = pd.Series([14, 3.28, 1.26], index=['中国', '美国', '日本'])
print(f"s的内容是{s},数据类型是:{type(s)}")

# note to_frame()方法
df = pd.Series(np.arange(1, 5), index=list('abcd')).to_frame()
print(f"这是使用to_frame创建的DataFrame{df},{type(df)}")
'''
a  1
b  2
c  3
d  4,<class 'pandas.core.frame.DataFrame'>
'''

df2 = pd.DataFrame(s, )
print(df2)
print(type(df2))
# df.apply(lam)

# 通过字典创建
df_dict = {'name': ['张三', '李四', '王五', '赵六'],
           'age': [18, 24, 56, 77],
           'address': ['广州', '北京', '上海', '杭州']
           }
df3 = pd.DataFrame(df_dict)
print(f"df3的内容是{df3}\n数据类型是{type(df3)}")

# 通过列表创建
list1 = [{'name': '张三', 'age': 19, 'tel': 112}, {'name': '李四', 'age': 55},
         {'name': '赵武', 'age': '99', 'tel': 434}]
df4 = pd.DataFrame(list1)
print(df4)

# 通过二维列表创建
works = [['职位名称', '职位类别', '人数', '地点', '发布时间'],
         ['python开发工程师', '技术类', '2', '上海', '2018-10-23'], ['python后端', '技术类', '2', '上海', '2018-10-23'],
         ['高级Python开发工程师', '技术类', '2', '上海', '2018-10-23'],
         ['python架构师', '技术类', '1', '上海', '2018-10-23'],
         ['Python数据开发工程师', '技术类', '1', '上海', '2018-10-23'],
         ['高级图像算法研发工程师', '技术类', '1', '上海', '2018-10-23'],
         ['高级AI开发工程师', '技术类', '4', '上海', '2018-10-23'],
         ['后台开发工程师', '技术类', '1', '上海', '2018-10-23'],
         ['Python开发（自动化运维方向）', '技术类', '1', '上海', '2018-10-23'],
         ['Python数据挖掘讲师', '技术类', '1', '上海', '2018-10-23']]

works2 = [['python开发工程师', '技术类', '2', '上海', '2018-10-23'],
          ['python后端', '技术类', '2', '上海', '2018-10-23'],
          ['高级Python开发工程师', '技术类', '2', '上海', '2018-10-23'],
          ['python架构师', '技术类', '1', '上海', '2018-10-23'],
          ['Python数据开发工程师', '技术类', '1', '上海', '2018-10-23'],
          ['高级图像算法研发工程师', '技术类', '1', '上海', '2018-10-23'],
          ['高级AI开发工程师', '技术类', '4', '上海', '2018-10-23'],
          ['后台开发工程师', '技术类', '1', '上海', '2018-10-23'],
          ['Python开发（自动化运维方向）', '技术类', '1', '上海', '2018-10-23'],
          ['Python数据挖掘讲师', '技术类', '1', '上海', '2018-10-23']]

df = pd.DataFrame(data=works[1:], columns=works[0])
print(df)
# 如果没有字段名,可以自行指定
df2 = pd.DataFrame(works2, columns=['岗位名称', '岗位类别', '人数', '工作地点', '发布日期'])
print(df2)


# Data Frame 的基础属性
print(df4.shape)  # 查看行数 列数
print(df4.info())  # 查看基本信息
print(df4.shape[0])  # 查看 列数
print(df4.shape[1])  # 查看 列数
print(df4.dtypes)  # 查看列数据类型
print(df4.ndim)  # 查看数据维度
print(df4.index)  # 查看行索引
print(df4.columns)  # 列索引
print(df4.values)  # 对象值,二维数组

# DataFrame 的整体情况
print(df4.head(5))  # 查看前5行数据
print(df4.tail(5))  # 查看后5行数据
print(df4.info)  # 查看列的基本信息
print("-" * 50)
print(df4.describe())  # 快速完成基本统计
print(df4.items)
print(type(df4.items))
print("-" * 50)
# DataFrame 的排序方法
df4['age'] = df4['age'].astype(int)
print(df4.sort_values(by='age', ascending=False))  # 降序排序

import pandas as pd


def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:
    low_count = len(accounts[accounts['income'] < 20000])
    average_count = (accounts[(accounts['income'] >= 20000) & (accounts['income'] < 50000)]).sum()
    hight_count = (accounts[accounts['income'] > 50000]).count()
    print(average_count)
    return pd.DataFrame({'category': [low_count, average_count, hight_count],
                         'account_count': ['Low Salary', 'Average Salary', 'High Salary']})


import pandas as pd


def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:
    low_count = (accounts['income'] < 20000).sum()
    average_count = ((accounts['income'] >= 20000) & (accounts['income'] <= 50000)).sum()
    high_count = (accounts['income'] > 50000).sum()

    ans = pd.DataFrame({
        'category': ['Low Salary', 'Average Salary', 'High Salary'],
        'accounts_count': [low_count, average_count, high_count]
    })

    return ans
