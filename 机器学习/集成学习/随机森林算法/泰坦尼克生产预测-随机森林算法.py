from  sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split,GridSearchCV
from sklearn.metrics import accuracy_score
import pandas as pd



# 加载数据
data = pd.read_csv(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\机器学习\public_data\taitan_train.txt')

print(data.head())
data['Sex']= data['Sex'].map({'female':0,'male':1})
# 查看缺失值
print(data.isnull().sum())

# 填充缺失值
data['Age'].fillna(data['Age'].mean(), inplace=True)

# 实例化模型算法对象

estimator = RandomForestClassifier()

# 划分训练集和测试集
x_train,x_test,y_train,y_test = train_test_split(data[['Pclass','Sex','Age']],data['Survived'],test_size=0.2,random_state=42)

# 标准化
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)



# 建立网格参数
param ={'n_estimators':[120,200,300,500,800,1200],'max_depth':[5,8,15,25,30]}

# 使用GridSearchCv进行网格搜索

model1 = GridSearchCV(param_grid=param,cv=3,estimator=estimator)
model1.fit(x_train,y_train)

# 模型评估
y_pred = model1.predict(x_test)
print(accuracy_score(y_test,y_pred))

# 查看混合矩阵
from sklearn.metrics import classification_report,roc_curve,roc_auc_score,recall_score,precision_score,f1_score
print(f'分类报告\n',classification_report(y_test,y_pred))
score = accuracy_score(y_test,y_pred)
print(f"模型评分为{score*100:.2f}%")
print(f"准确率: {accuracy_score(y_test, y_pred):.2%}")
print(f"召回率: {recall_score(y_test, y_pred):.2%}")
print(f"精确率: {precision_score(y_test, y_pred):.2%}")
print(f"F1分数: {f1_score(y_test, y_pred):.2%}")






