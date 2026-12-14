from sklearn.datasets import make_classification
import matplotlib.pyplot as plt
import matplotlib
from collections import Counter

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体（黑体）
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
matplotlib.use('TkAgg')  # 强制使用兼容性更好的后端

# 导入数据
X, y = make_classification(n_samples=5000, n_features=2,  # 特征个数
                           n_informative=2,  # 多信息特征的个数
                           n_redundant=0,  # 冗余信息，informative特征的随机线性组合
                           n_repeated=0,  # 重复信息，随机提取n_informative和n_redundant 特征
                           n_classes=3,  # 分类类别
                           n_clusters_per_class=1,  # 某一个类别是由几个cluster构成的
                           weights=[0.01, 0.05, 0.94],  # 列表类型，权重比
                           random_state=0)

# 查看各个标签的样本
print(Counter(y))

# 画出数据分布图

plt.scatter(x=X[:, 0], y=X[:, 1], c=y)

plt.show()

# 随机过采样
from imblearn.over_sampling import RandomOverSampler

ros = RandomOverSampler(random_state=0)
X_resampled, y_resampled = ros.fit_resample(X, y)
print(Counter(y_resampled))
# 画出数据分布图
plt.scatter(x=X_resampled[:, 0], y=X_resampled[:, 1], c=y_resampled)
plt.show()

# SMOTE过采样
from imblearn.over_sampling import SMOTE

smote = SMOTE(random_state=0)
X_resampled, y_resampled = smote.fit_resample(X, y)
print(Counter(y_resampled))
# 画出数据分布图
plt.scatter(x=X_resampled[:, 0], y=X_resampled[:, 1], c=y_resampled)
plt.show()
