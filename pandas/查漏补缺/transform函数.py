"""
Pandas具有很多强大的功能，transform就是其中之一，利用它可以高效地汇总数据且不改变数据行数，
transform是一种什么数据操作？如果熟悉SQL的窗口函数，就非常容易理解了，该函数的核心功能是，既计算了统计值，又保留了明细数据。
为了更好地理解transform和agg的不同，下面从实际的应用场景出发进行对比。
aggregation会返回数据的缩减版本，而transformation能返回完整数据的某一变换版本供我们重组。
这样的transformation，输出的形状和输入一致。一个常见的例子是通过减去分组平均值来居中数据。

"""
import numpy as np
import pandas as pd

# 数据构造
data = pd.DataFrame(
    {"company": ['百度', '阿里', '百度', '阿里', '百度', '腾讯', '腾讯', '阿里', '腾讯', '阿里'],
     "salary": [43000, 24000, 40000, 39000, 8000, 47000, 25000, 16000, 21000, 38000],
     "age": [25, 34, 49, 42, 28, 23, 45, 21, 34, 29]})

print(data)
# 1、transform作用于Series
# 当transform作用于单列Series时较为简单 ，对salary列进行transform变换我们可以传入任意的非聚合类函数，比如对工资列对数化
data2 = data.assign(salary_log=data['salary'].transform(np.log))
print(data2)
# 除了内置函数，还可以传入lambda函数
# 将年龄全部加5
data['age'] = data['age'].transform(lambda x: x + 5)
print(data)

# 2、多个变换函数

# 也可以传入包含多个变换函数的列表来一口气计算出多列结果：

ts = data['salary'].transform([np.log, lambda x: x + 1, np.sqrt])
print(ts)
print('-' * 80)
# 而又因为transform传入的函数，在执行运算时接收的输入参数是对应的整列数据，所以我们可以利用这个特点实现诸如数据标准化、归一化等需要依赖样本整体统计特征的变换过程：
# 利用transform进行数据标准化
data['salary'].transform(lambda s: (s - s.mean()) / s.std())

# 2、 transform作用于DataFrame
# 当transform作用于整个DataFrame时，实际上就是将传入的所有变换函数作用到每一列中

# test_df = data.loc[:, ['age', 'salary']].transform([np.mean, lambda x: x + 100000])
# print(test_df)

# data.loc[:,'salary':'age'].transform(lambda s:(s-s.mean()) /s.std())
print('-' * 80)
df = data.loc[:, 'salary':'age'].transform(lambda x: x + 100000)
print(df)
print('-' * 80)
# 而当传入多个变换函数时，对应的返回结果格式类似agg中的机制，会生成MultiIndex格式的字段名
data.loc[:, 'salary': 'age'].transform([np.log, lambda s: s + 1])
#   salary                age
#          log <lambda>       log <lambda>
# 0  10.668955    43001  3.218876       26
# 1  10.085809    24001  3.526361       35
# 2  10.596635    40001  3.891820       50
# 3  10.571317    39001  3.737670       43
# 4   8.987197     8001  3.332205       29
# 5  10.757903    47001  3.135494       24
# 6  10.126631    25001  3.806662       46
# 7   9.680344    16001  3.044522       22
# 8   9.952278    21001  3.526361       35
# 9  10.545341    38001  3.367296       30

# 而且由于作用的是DataFrame，还可以利用字典以键值对的形式，一口气为每一列配置单个或多个变换函数：
test = (data.loc[:, 'salary':'age'].transform({
    'salary': [lambda x: x + 100, np.log, np.count_nonzero],
    'age': [np.log, np.sqrt]

}))
print(test)

# 3、transform作用于groupby分组后
# 新增一列salary_mean，代表该公司的平均薪水
# 错误示范: data.assign(salary = df['salary'].transform(data.groupby('company')['salary'].mean()))
data['salary_mean'] = data.groupby('company')['salary'].transform(np.mean)
print(data.sort_values('company'))
