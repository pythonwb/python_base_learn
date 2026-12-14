import joblib
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, precision_score, f1_score, classification_report, \
    roc_auc_score
from sklearn.metrics import roc_curve, roc_auc_score
import matplotlib.pyplot as plt
import matplotlib

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体（黑体）
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
matplotlib.use('TkAgg')  # 强制使用兼容性更好的后端
# 读取数据（建议添加异常处理）
try:
    data = pd.read_csv(r"./data/signals - 副本.csv", encoding='gbk')  # 根据实际情况调整编码

except Exception as e:
    print(f"文件读取失败: {str(e)}")
    exit()

print("数据样例:")
print(data.head())
print(f"原始数据量: {len(data)}")

# 数据清洗优化
# 去重策略调整（根据业务需求确定关键字段）
key_columns = ['tick_timestamp', 'code', 'current_pct', 'cur_volume']
df = data.drop_duplicates(subset=key_columns, keep='last')
print(f"去重后数据量: {len(df)}")
gr = df.groupby('limit_up')['limit_up'].count()
print(gr)
# 标签处理优化（确保只有0/1）
df['limit_up'] = df['limit_up'].astype(int)
df['limit_up'] = df['limit_up'].apply(lambda x: 1 if x >= 1 else 0)  # 处理可能的异常值

# 检查类别分布
print("\n类别分布:")
print(df['limit_up'].value_counts(normalize=True))

print(df.columns)

# 特征工程改进
# 明确指定特征列（示例列名，请根据实际数据调整）
feature_columns = [
    'current_pct',
    'cur_volume',
    'hist_vol',  # 添加历史波动率
    'bp_ratio',
    'big_order_ratio',
    'spread',
    'vol_comp',
    'price'  # 添加价格特征
]

# 检查是否存在缺失值
missing_values = df[feature_columns].isnull().sum()
print("\n缺失值统计:")
print(missing_values[missing_values > 0])

# 处理缺失值（示例：删除缺失记录）
df_clean = df.dropna(subset=feature_columns)

# 划分数据集（添加stratify参数保持类别分布）
X = df_clean[feature_columns]
y = df_clean['limit_up']
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=1,
    stratify=y  # 保持类别比例
)

# 标准化处理（保留标准化器以便后续使用）
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 模型训练优化（添加类别权重）
# 计算类别权重
class_weight = 'balanced'  # 自动调整权重解决类别不平衡

# 使用优化后的逻辑回归参数
model = LogisticRegression(
    class_weight=class_weight,
    max_iter=1000,  # 增加迭代次数确保收敛
    solver='saga',  # 适用于大型数据集
    penalty='elasticnet',  # 弹性网络正则化
    l1_ratio=0.5  # 混合L1/L2正则化
)

# model = joblib.load('./limit_up_model.pkl')
model.fit(X_train_scaled, y_train)

# 模型评估优化
y_pred = model.predict(X_test_scaled)
y_proba = model.predict_proba(X_test_scaled)[:, 1]  # 获取预测概率

print("\n=== 模型评估 ===")
print(f"准确率: {accuracy_score(y_test, y_pred):.2%}")
print(f"召回率: {recall_score(y_test, y_pred):.2%}")
print(f"精确率: {precision_score(y_test, y_pred):.2%}")
print(f"F1分数: {f1_score(y_test, y_pred):.2%}")

print("\n分类报告:")
print(classification_report(y_test, y_pred))

print("\n特征重要性:")
for feat, importance in zip(feature_columns, model.coef_[0]):
    print(f"{feat}: {importance:.4f}")

# 预测结果分析
results = pd.DataFrame({
    '实际值': y_test,
    '预测值': y_pred,
    '涨停概率': y_proba
})
print("\n预测结果样例:")
print(results.sort_values(by='涨停概率', ascending=False).head(10))
saved_data = {
    'model': model,
    'preprocessor': scaler,
    'feature_columns': feature_columns  # 新增此行
}
# joblib.dump(saved_data, r'../模型训练/limit_up_model.pkl')
# print("模型保存成功")
"""
计算ROC曲线面积，即AUC值
"y_true:每个样本的真实类别，必须为0(反例),1(正例)标记
"y_score:预测得分，可以是正类的估计概率、置信值或者分类器方法的返回值
# 0.5~1之间，越接近于1约好
y_test =np.where(y_test>2.5，1，0)
print("AUC指标:”，roc auc score(y test,y predict)
。AUC只能用来评价二分类
·AUC非常适合评价样本不平衡中的分类器性能
AUC对正负类的区分能力较好（>0.7），但未达到优秀水平（>0.85）。
"""
# AUC 指标计算
print('AUC指标:', roc_auc_score(y_test, y_proba))

# 绘制ROC曲线


# 计算 ROC 曲线
fpr, tpr, thresholds = roc_curve(y_test, y_proba)
auc = roc_auc_score(y_test, y_proba)

# 绘图
plt.figure()
plt.plot(fpr, tpr, label=f'ROC Curve (AUC = {auc:.2f})')
plt.plot([0, 1], [0, 1], 'k--')  # 对角线
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curve for Disease Diagnosis Model')
plt.legend()
plt.show()
