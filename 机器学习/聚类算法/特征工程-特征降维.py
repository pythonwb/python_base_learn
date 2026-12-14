from sklearn.feature_selection import VarianceThreshold
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt




# 加载数据


def variance_explained():
    """
    方差过滤,进行降维处理
    :return:
    """
    data = pd.read_csv('../public_data/训练数据集.csv')
    print(data.head())
    print(data.describe())
    # 去除明显无关的列
    X = data.drop(['record_time','tick_timestamp','code','limit_up','name','stock_code'],axis=1)
    # print(X.columns)
    y =data['limit_up']
    # 实例化
    var = VarianceThreshold(threshold=1) # 方差小于1的删除
    # 数据转换
    data = var.fit_transform(X)
    print(data)
    print(f'原始数据特征个数:{X.shape[1]}') # 31
    print(data.shape) # 20
    # 计算方差
    print(var.variances_) # 原始数据的方差计算结果
    print(len(var.variances_))

    # 画图
    plt.figure(figsize=(10,5))
    plt.plot(np.cumsum(var.variances_))
    plt.xlabel('Number of features')
    plt.ylabel('Cumulative variance explained')
    plt.show()

def pea_demo():
    """
    皮尔逊相关系数,演示
    :return:
    """
    import numpy as np
    import random
    from scipy.stats import pearsonr
    #自定义数据
    x=[12.5,15.3,23.2,26.4,33.5,34.4,39.4,45.2,55.4,60.9]
    y=[21.2,23.9,32.9,34.1,42.5,43.2,49.0,52.8,59.4,63.5]
    #计算相关系数
    r, p = pearsonr(x, y)
    print(f'相关系数:{r},p值:{p}')



def spearmanr_demo():
    """
    斯皮尔曼相关系数,演示
    :return:
    """
    import numpy as np
    import random
    from scipy.stats import spearmanr
    #自定义数据
    x=[12.5,15.3,23.2,26.4,33.5,34.4,39.4,45.2,55.4,60.9]
    y=[21.2,23.9,32.9,34.1,42.5,43.2,49.0,52.8,59.4,63.5]
    #计算相关系数
    r, p = spearmanr(x, y)
    print(f'相关系数:{r},p值:{p}')


def pca_demo():
    """
    PCA降维:主成分分析
    :return:
    """
    from sklearn.decomposition import PCA

    data = [
        [2, 8, 4, 5, 3, 0, 8],
        [6, 3, 0, 8, 4, 9, 1],
        [5, 4, 9, 1, 8, 4, 5]
    ]

    # 小数保留百分比
    pca = PCA(n_components=0.8) # 保留80%的信息
    data1 = pca.fit_transform(data)
    print(f'保留80%信息的结果为\n{data1}')
    """
    保留80%信息的结果为
        [[-4.59825759 -5.23560719]
         [ 8.53295028 -0.27865453]
         [-3.93469269  5.51426172]]
    """

    # 1.实例化PCA,整数指保留的维度数
    transform = PCA(n_components=3)
    data2 = transform.fit_transform(data)
    print(f'降为3维后的结果为\n{data2}')
    """
    降为3维后的结果为:
        [[-4.59825759e+00 -5.23560719e+00  9.76323167e-16]
        [ 8.53295028e+00 -2.78654528e-01  9.76323167e-16]
        [-3.93469269e+00  5.51426172e+00  9.76323167e-16]]
    原来的7列(7维)变为了指定的3维。
    """






if __name__ == '__main__':

    # variance_explained()
    # pea_demo()
    # spearmanr_demo()
    pca_demo()