"""
流程分析:
1.获取数据
2.数据分割,训练集和测试集
3.特征工程-标准化
4.模型训练-线性回归
5.模型评估

"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, SGDRegressor,Ridge,RidgeCV
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def linear_mode1():
    """
    线性回归:正规方程
    :return:
    """
    # 获取数据
    df = pd.read_csv('./data/boston.csv')

    # 划分测试集和训练集
    x_train, x_test, y_train, y_test = train_test_split(df.iloc[:, :-1], df.iloc[:, -1], test_size=0.2, random_state=1)
    # 特征工程-标准化
    transfer = StandardScaler()
    x_train = transfer.fit_transform(x_train)
    x_test = transfer.transform(x_test)
    # 训练模型
    est = LinearRegression()
    est.fit(x_train, y_train)
    # 模型的预测值

    print(f'这个模型的偏置(截距)是:\n{est.intercept_}')
    print(f'这个模型的系数是\n{est.coef_}')
    print(f'这个模型的R2得分是\n{est.score(x_test, y_test)}')
    y_predict = est.predict(x_test)
    #print(y_test)

    # print('模型预测值为\n', y_predict)
    # 评估模型
    ret = mean_squared_error(y_test, y_predict)
    print(f'这个模型的均方误差:{ret}')  # 越小越好

    # 平均绝对误差
    error = mean_absolute_error(y_test, y_predict)
    print('平均绝对误差为:\n', error)
    #



def linear_mode2():
    """
    线性回归:梯度下降
    :return:
    """
    # 获取数据
    df = pd.read_csv('./data/boston.csv')

    # 划分测试集和训练集
    x_train, x_test, y_train, y_test = train_test_split(df.iloc[:, :-1], df.iloc[:, -1], test_size=0.2, random_state=1)
    # 特征工程-标准化
    transfer = StandardScaler()
    x_train = transfer.fit_transform(x_train)
    x_test = transfer.transform(x_test)
    # 训练模型
    est = SGDRegressor(learning_rate='constant', eta0=1)
    est.fit(x_train, y_train)
    # 模型的预测值

    print(f'这个模型的偏置(截距)是:\n{est.intercept_}')
    print(f'这个模型的系数是\n{est.coef_}')
    print(f'这个模型的R2得分是\n{est.score(x_test, y_test)}')
    y_predict = est.predict(x_test)
    #print(y_test)

    # print('模型预测值为\n', y_predict)
    # 评估模型
    ret = mean_squared_error(y_test, y_predict)
    print(f'这个模型的均方误差:{ret}')  # 越小越好

    # 平均绝对误差
    error = mean_absolute_error(y_test, y_predict)
    print('平均绝对误差为:\n', error)
    #


def linear_mode3():
    """
    线性回归:岭回归
    :return:
    """
    # 获取数据
    df = pd.read_csv('./data/boston.csv')

    # 划分测试集和训练集
    x_train, x_test, y_train, y_test = train_test_split(df.iloc[:, :-1], df.iloc[:, -1], test_size=0.2, random_state=1)
    # 特征工程-标准化
    transfer = StandardScaler()
    x_train = transfer.fit_transform(x_train)
    x_test = transfer.transform(x_test)
    # 训练模型
    # est = Ridge(alpha=0.1)
    est = RidgeCV(alphas=(0.001,0.002,0.01,10,100,1)) # 交叉验证

    est.fit(x_train, y_train)
    # 模型的预测值

    print(f'这个模型的偏置(截距)是:\n{est.intercept_}')
    print(f'这个模型的系数是\n{est.coef_}')
    print(f'这个模型的R2得分是\n{est.score(x_test, y_test)}')
    y_predict = est.predict(x_test)
    #print(y_test)

    # print('模型预测值为\n', y_predict)
    # 评估模型
    ret = mean_squared_error(y_test, y_predict)
    print(f'这个模型的均方误差:{ret}')  # 越小越好

    # 平均绝对误差
    error = mean_absolute_error(y_test, y_predict)
    print('平均绝对误差为:\n', error)
    #




if __name__ == '__main__':
    linear_mode1()
    print("-"*109)
    linear_mode2()
    print("-" * 109)
    linear_mode3()



