# 获取小数据集

from sklearn.datasets import load_iris, fetch_20newsgroups
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import matplotlib

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体（黑体）
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
matplotlib.use('TkAgg')  # 强制使用兼容性更好的后端

iris = load_iris()
# print(iris)

# 获取大数据集
#
# news = fetch_20newsgroups() # 会从网络进行下载
# print(news)

# 数据集描述
# print(f"数据集特征值是:\n{iris.data}")
# print(f"数据集目标值是:\n{iris['target']}")
# print(f"数据集特征名称是:\n{iris.feature_names}")
# print(f"数据集目标名称是:\n{iris.target_names}")

# 查看数据分布

df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target
print(df)


def plot_iris(df, col1, col2):
    sns.lmplot(x=col1, y=col2, data=df, hue='target', fit_reg=False)
    plt.xlabel(col1)
    plt.ylabel(col2)
    plt.title("鸢尾花分布图")
    plt.show()


# 查看不同特征下面的数据分布
# plot_iris(df, 'sepal width (cm)', 'petal width (cm)')
# plot_iris(df, 'sepal length (cm)', 'sepal width (cm)')

# 数据集的划分
x_train,x_test,y_train,y_test =train_test_split(iris.data,iris.target,test_size=0.2,random_state=22,) #特征值,目标值,测试值占比,随机数种子,传入的数据参数为arrary
print(f'训练集的特征值为\n{x_train}')
print(f'训练集的目标值为\n{y_train}')
print(f'测试集的特征值为\n{x_test}')
print(f'测试集的目标值为\n{y_test}')



