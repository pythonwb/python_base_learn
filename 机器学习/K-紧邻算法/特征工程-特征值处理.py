import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler


# 定义一个函数对数据进行标准化处理演示

def minmax_demo():
    """
    归一化演示
    :return:
    """
    # 读取数据
    data = pd.read_csv('data/dating.txt')
    print(data)
    # 1,实例化
    transfer = MinMaxScaler(feature_range=(3, 5))  # feature_range 表示转换的范围,也可以设置为(0,1)

    # 2.转换,调用fir_transform
    transformed_data = transfer.fit_transform(data[["milage", "Liters", "Consumtime"]])
    print(transformed_data)


minmax_demo()

"""
2.5 归一化总结
注意最大值最小值是变化的，另外，最大值与最小值非常容易受异常点影响，所以这种方法鲁棒性较差，只适合传统精确小数据场景。
# 如果数据量较大,应该使用标准化的方式进行处理
"""

"""
3 标准化
3.1 定义
通过对原始数据进行变换把数据变换到均值为0,标准差为1范围内
"""


def stand_demo():
    """
    标准化演示
    :return:
    """
    # 读取数据
    data = pd.read_csv('data/dating.txt')
    print(data)
    # 1,实例化
    transfer = StandardScaler()

    # 2.转换,调用fir_transform
    transformed_data = transfer.fit_transform(data[["milage", "Liters", "Consumtime"]])
    print(f'标准化之后的数据:{transformed_data}')
    """
    为什么transfer不是实例化对象, transfer.mean_ 能计算出平均值？
    因为 StandardScaler 在调用 fit_transform() 时，内部会执行以下操作：
    fit() 阶段：计算数据的均值（mean_）和标准差（scale_），并将这些统计量存储在对象属性中
    transform() 阶段：使用计算好的统计量对数据进行标准化
    即使你没有显式调用 fit()，fit_transform() 也会自动完成这两个步骤，这就是为什么 transfer.mean_ 能访问到平均值。
    """
    print(f'每一列的方差:{transfer.var_}')
    print(f'每一列的平均值:{transfer.mean_}')



stand_demo()
