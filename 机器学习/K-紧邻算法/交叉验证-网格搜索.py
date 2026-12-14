from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

# 加载数据
iris = load_iris()

# 划分数据集

x_train, x_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=33)

# 数据处理,标准化
transfer = StandardScaler()
x_train = transfer.fit_transform(x_train)
x_test = transfer.transform(x_test)

# 选择机器学习算法-Knn


# 实例化估计器
estimator = KNeighborsClassifier()
# 准备要调优的参数
param_dict = {"n_neighbors": [1, 3, 5]}
# 交叉验证
estimator = GridSearchCV(estimator, param_grid=param_dict, cv=3)  # 3折交叉验证

# fit 数据进行训练
estimator.fit(x_train, y_train)

y_predict = estimator.predict(x_test)

# 评估模型效果
# 方法一:对比预测结果和真实数据集

accounts = sum(y_predict == y_test)
print(f'准确率为:{ accounts/ len(y_test):.2%}')

# 方法二:使用模型本身的api
score = estimator.score(x_test, y_test)
print(f"准确率为:{score:.2%}")

# 进行评估,查看最终选择的结果和交叉验证的结果
print(f'在交叉验证中最好的结果是:\n{estimator.best_score_:.2%}')
print(f"最好的参数模型:\n{estimator.best_estimator_}")
print(f"每次交叉验证后的准确率结果:\n{estimator.cv_results_}")