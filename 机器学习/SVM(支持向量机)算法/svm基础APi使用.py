from sklearn import svm


X =[[0, 0], [1, 1]]
y = [0, 1]
clf = svm.SVC(C=1.0) # 创建分类器对象,C值越小,分类间隔越大,容易欠拟合;C值越大,分类间隔越小,容易过拟合
clf.fit(X, y) # 训练分类器
print(clf.predict([[2., 2.]])) # 预测