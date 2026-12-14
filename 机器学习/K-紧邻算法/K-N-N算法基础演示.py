import skleanr
from sklearn.neighbors import KNeighborsClassifier

# 基础演示

# 构造数据集
x = [[0], [1], [2], [3]]
y = [0, 0, 1, 1]

# 机器学习模型训练

# 实例化APi
estimator = KNeighborsClassifier(n_neighbors=2)  # n_neighbors=2表示2个邻居
# 使用fit 方法进行训练
estimator.fit(x, y)
# 预测
print(estimator.predict([[1.2]]))  # 预测1.2属于哪个分类
# [0]
print(estimator.predict([[2.5]]))  # [1]

# 评估模型
print(estimator.score(x, y))  # 评估模型在训练集上的准确率, # 0.75
