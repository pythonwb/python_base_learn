from sklearn.metrics import roc_curve, roc_auc_score
import matplotlib.pyplot as plt
import matplotlib
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体（黑体）
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
#matplotlib.use('TkAgg')  # 强制使用兼容性更好的后端
# 模拟数据（实际标签和预测概率）
y_true = [1]*20 + [0]*80  # 20个正类，80个负类
y_proba = [0.95, 0.83] + [0.45]*10 + [0.12]*70 + [0.3]*18  # 模拟概率分布
"""
thresholds（阈值）：分类模型输出的概率需要转化为类别标签，通常设定一个阈值，比如0.5。超过阈值的样本被判定为正类，否则为负类。不同的阈值会影响分类结果，进而影响FPR和TPR。所以，thresholds应该是一个数组，包含所有用于计算FPR和TPR的阈值点。
fpr（False Positive Rate，假阳性率）：假阳性率是指实际为负类的样本中被错误判定为正类的比例。计算公式是FPR = FP / (FP + TN)，其中FP是假阳性数，TN是真阴性数。在ROC曲线中，FPR作为横轴，表示模型将负类错误分类为正类的概率。
tpr（True Positive Rate，真阳性率）：也称为召回率或敏感度，指实际为正类的样本中被正确判定为正类的比例。计算公式是TPR = TP / (TP + FN)，其中TP是真阳性数，FN是假阴性数。在ROC曲线中，TPR作为纵轴，表示模型正确识别正类的能力。
"""
# 计算 ROC 曲线
fpr, tpr, thresholds = roc_curve(y_true, y_proba)
auc = roc_auc_score(y_true, y_proba)
print(f'ROC AUC: {auc:.2f}')

# 绘图
plt.figure()
plt.plot(fpr, tpr, label=f'ROC Curve (AUC = {auc:.2f})')
plt.plot([0, 1], [0, 1], 'k--')  # 对角线
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('ROC Curve for Disease Diagnosis Model')
plt.legend()
plt.show()