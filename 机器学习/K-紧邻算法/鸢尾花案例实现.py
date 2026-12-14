from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

# 导入数据\
iris = load_iris()

# 数据基本处理,划分测试集和训练集

x_train, x_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=2)

# 对数据集进行标准化,特征工程处理
# 特征工程,标准化
transfer = StandardScaler()
x_train = transfer.fit_transform(x_train)  # 训练集,计算并转换
# note ,fit() 的本质是学习过程,因为在这里计算了相关统计指标,比如标准差,均值等,然后用于测试集的预测,所以只能用于训练集,不然容易出现过拟合的问题
# note 测试集仅仅进行转换不进行计算,避免模型提前获取数据信息
x_test = transfer.transform(x_test)

# 进行机器学习算法-KNN预测
# 实例化一个估计器
estimator = KNeighborsClassifier(n_neighbors=5)
# 进行模型训练
estimator.fit(x_train, y_train)
# 预测
y_predict = estimator.predict(x_test)
print(y_predict)
print(y_test)

# 模型评估
# 方法一:对比真实值和预测值
print(y_predict == y_test)
correct = sum(y_predict == y_test)
total = len(y_test)
print(f"手动计算准确率: {correct}/{total} = {correct / total:.2%}")

# 方法二：准确率计算（推荐）
acc_score = estimator.score(x_test, y_test)  # 计算测试集的预测表现

print(f"准确率: {acc_score:.2%}")
