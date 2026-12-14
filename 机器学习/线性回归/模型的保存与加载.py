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
from sklearn.linear_model import LinearRegression, SGDRegressor, Ridge, RidgeCV
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib


def dump_load():
    """
    模型保存和加载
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
    # est = RidgeCV(alphas=(0.001, 0.002, 0.01, 10, 100, 1))  # 交叉验证
    #
    # est.fit(x_train, y_train)
    # 模型的预测值
    # note 保存模型
    # joblib.dump(est, './data/test.pkl')  # 保存的模型,和保存的地址

    # note 加载模型
    est = joblib.load('./data/test.pkl')

    print(f'这个模型的偏置(截距)是:\n{est.intercept_}')
    print(f'这个模型的系数是\n{est.coef_}')
    print(f'这个模型的R2得分是\n{est.score(x_test, y_test)}')
    y_predict = est.predict(x_test)
    # print(y_test)

    # print('模型预测值为\n', y_predict)
    # 评估模型
    ret = mean_squared_error(y_test, y_predict)
    print(f'这个模型的均方误差:{ret}')  # 越小越好

    # 平均绝对误差
    error = mean_absolute_error(y_test, y_predict)
    print('平均绝对误差为:\n', error)
    #


if __name__ == '__main__':
    dump_load()
