import matplotlib.pyplot  as plt
from sklearn.datasets._samples_generator import make_blobs
from sklearn.cluster import KMeans
from sklearn.metrics import calinski_harabasz_score
from sklearn.datasets import make_blobs
# 创建数据集
# X为样本特征,Y为本簇类别,共1000个样本,每个样本4个特征,共4个簇

# 簇中心在,[-1,-1],[0,0],[1,1],[2,2],簇方差分别为[0.4,0.2,0.2,0.2]

# 生成数据集
X, y = make_blobs(
    n_samples=1000,
    n_features=2,
    centers=[[-1,-1], [0,0], [1,1], [2,2]],
    cluster_std=[0.4, 0.2, 0.2, 0.2],
    random_state=9
)
import seaborn as sns
# 可视化（使用圆形标记）
sns.scatterplot(x=X[:,0],y=X[:,1],hue=y,palette='deep',s=40)
plt.title("Dataset with Circular Markers")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.show()

# 使用K-means 继续聚类,并使用CH方法进行评估
estimator = KMeans(n_clusters=3,random_state=0,n_init=10) # n_clusters 制定了分类的对象的数量,表示分为n类不同的类别,n_clusters=3,表示分为3类
y_pre = estimator.fit_predict(X) # note 聚类算法可以一步到位
# print(y_pre)

# 再次进行可视化绘图
sns.scatterplot(x=X[:,0],y=X[:,1],hue=y_pre,palette='deep',s=40)
plt.show()

# 整体预测表现
print(calinski_harabasz_score(X,y_pre)) # 值越大表示越好

# 试试网格搜索
from sklearn.model_selection import GridSearchCV

params_grid = {'n_clusters':range(2,10,1)}

estimator = KMeans(random_state=0,n_init=10)

Gr=GridSearchCV(param_grid=params_grid,estimator=estimator)

# 修正：需要自定义评分函数（GridSearchCV默认不支持无监督评分）
def scorer(estimator, X):
    labels = estimator.fit_predict(X)
    return calinski_harabasz_score(X, labels)

grid = GridSearchCV(
    estimator=estimator,
    param_grid=params_grid,
    scoring=scorer,  # 使用自定义评分
    cv=3,            # 交叉验证折数
    verbose=1
)
grid.fit(X)

# 7. 输出最佳参数
print("\nGrid Search Results:")
print(f"Best n_clusters: {grid.best_params_['n_clusters']}")
print(f"Best CH Score: {grid.best_score_:.2f}")

# 8. 最佳模型可视化
best_kmeans = grid.best_estimator_
y_best = best_kmeans.predict(X)
plt.figure()
sns.scatterplot(x=X[:,0], y=X[:,1], hue=y_best, palette='deep', s=40)
plt.title(f"Optimal Clusters (n={grid.best_params_['n_clusters']})")
plt.show()