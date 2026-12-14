from xgboost import XGBClassifier
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction import DictVectorizer

df = pd.read_csv(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\机器学习\public_data\taitan_train.txt')

# print(df.head())

# 缺失值处理
df['Age']=df['Age'].fillna(df['Age'].mean())



# print(df.isnull().sum())
X= df[['Pclass','Age','Sex']]
y= df['Survived']

# 划分数据集
x_train,x_test ,y_train,y_test = train_test_split(X,y,test_size=0.3,random_state=9)

# 编码转换,将特征类型进行编码转换
transform = DictVectorizer()
x_train = transform.fit_transform(x_train.to_dict(orient='records'))
x_test = transform.transform(x_test.to_dict(orient='records'))  # 关键修正点,对于测试集不能使用fit

print(x_test.shape)

# 实例化模型
model = XGBClassifier()
# 模型训练
model.fit(x_train,y_train)

y_pred = model.predict(x_test)
y_prob = model.predict_proba(x_test)
print(f'模型评分:{model.score(x_test,y_test)}')

# 模型调优
# 针对max_depth 进行调优
depth_range =range(10)
score =[]
for depth in depth_range:
    estimator = XGBClassifier(eta=1,gamma=0,max_depth=depth)
    estimator.fit(x_train,y_train)

    sc = estimator.score(x_test,y_test)
    score.append(sc)

print(score)


# 结果可视化
import matplotlib.pyplot as plt

plt.plot(depth_range,score)
plt.xlabel('max_depth')
plt.ylabel('score')
plt.legend()
plt.show()

# 网格参数调优
from sklearn.model_selection import GridSearchCV

param_grid = {
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.1, 0.2],
    'subsample': [0.6, 0.8, 1.0]
}

grid = GridSearchCV(estimator=XGBClassifier(),param_grid=param_grid,cv=5)
grid.fit(x_train, y_train)
print(f'最优模型:',grid.best_estimator_)
print(f'最佳得分{grid.best_score_}')