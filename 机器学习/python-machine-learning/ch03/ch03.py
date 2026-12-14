#!/usr/bin/env python
# coding: utf-8

# *Python Machine Learning 3rd Edition* by [Sebastian Raschka](https://sebastianraschka.com), Packt Publishing Ltd. 2019
# 
# Code Repository: https://github.com/rasbt/python-machine-learning-book-3rd-edition
# 
# Code License: [MIT License](https://github.com/rasbt/python-machine-learning-book-2nd-edition/blob/master/LICENSE.txt)

# # Python Machine Learning - Code Examples

# # Chapter 3 - A Tour of Machine Learning Classifiers Using Scikit-Learn

# Note that the optional watermark extension is a small IPython notebook plugin that I developed to make the code reproducible. You can just skip the following line(s).

# In[ ]:


get_ipython().run_line_magic('load_ext', 'watermark')
get_ipython().run_line_magic('watermark', '-a "Sebastian Raschka" -u -d -p numpy,pandas,matplotlib,sklearn')


# *The use of `watermark` is optional. You can install this Jupyter extension via*  
# 
#     conda install watermark -c conda-forge  
# 
# or  
# 
#     pip install watermark   
# 
# *For more information, please see: https://github.com/rasbt/watermark.*

# ### Overview

# - [Choosing a classification algorithm](#Choosing-a-classification-algorithm)
# - [First steps with scikit-learn](#First-steps-with-scikit-learn)
#     - [Training a perceptron via scikit-learn](#Training-a-perceptron-via-scikit-learn)
# - [Modeling class probabilities via logistic regression](#Modeling-class-probabilities-via-logistic-regression)
#     - [Logistic regression intuition and conditional probabilities](#Logistic-regression-intuition-and-conditional-probabilities)
#     - [Learning the weights of the logistic cost function](#Learning-the-weights-of-the-logistic-cost-function)
#     - [Training a logistic regression model with scikit-learn](#Training-a-logistic-regression-model-with-scikit-learn)
#     - [Tackling overfitting via regularization](#Tackling-overfitting-via-regularization)
# - [Maximum margin classification with support vector machines](#Maximum-margin-classification-with-support-vector-machines)
#     - [Maximum margin intuition](#Maximum-margin-intuition)
#     - [Dealing with the nonlinearly separable case using slack variables](#Dealing-with-the-nonlinearly-separable-case-using-slack-variables)
#     - [Alternative implementations in scikit-learn](#Alternative-implementations-in-scikit-learn)
# - [Solving nonlinear problems using a kernel SVM](#Solving-nonlinear-problems-using-a-kernel-SVM)
#     - [Using the kernel trick to find separating hyperplanes in higher dimensional space](#Using-the-kernel-trick-to-find-separating-hyperplanes-in-higher-dimensional-space)
# - [Decision tree learning](#Decision-tree-learning)
#     - [Maximizing information gain – getting the most bang for the buck](#Maximizing-information-gain-–-getting-the-most-bang-for-the-buck)
#     - [Building a decision tree](#Building-a-decision-tree)
#     - [Combining weak to strong learners via random forests](#Combining-weak-to-strong-learners-via-random-forests)
# - [K-nearest neighbors – a lazy learning algorithm](#K-nearest-neighbors-–-a-lazy-learning-algorithm)
# - [Summary](#Summary)

# <br>
# <br>

# <br>
# <br>

# In[ ]:


from IPython.display import Image
get_ipython().run_line_magic('matplotlib', 'inline')


# # Choosing a classification algorithm

# ...

# # First steps with scikit-learn

# Loading the Iris dataset from scikit-learn. Here, the third column represents the petal length, and the fourth column the petal width of the flower examples. The classes are already converted to integer labels where 0=Iris-Setosa, 1=Iris-Versicolor, 2=Iris-Virginica.

# In[ ]:


from sklearn import datasets
import numpy as np

iris = datasets.load_iris()
X = iris.data[:, [2, 3]]
y = iris.target

print('Class labels:', np.unique(y))


# 在Python中，使用`sklearn`库的`datasets`模块加载Iris数据集是一个常见的任务，特别是在机器学习和数据科学中。Iris数据集是一个经典的多类分类问题数据集，包含150个样本，每个样本有4个特征（萼片长度、萼片宽度、花瓣长度、花瓣宽度），以及3个类别（山鸢尾、变色鸢尾和维吉尼亚鸢尾）。
# 
# 以下是使用`sklearn`加载Iris数据集的代码示例：
# 
# ```python
# from sklearn import datasets
# import numpy as np
# 
# # 加载Iris数据集
# iris = datasets.load_iris()
# 
# # 打印数据集的描述
# print(iris.DESCR)
# ```
# 
# 执行上述代码后，`iris`变量将包含以下属性：
# - `data`: 一个NumPy数组，包含150个样本的4个特征。
# - `target`: 一个数组，包含每个样本的类别标签（0、1、2）。
# - `target_names`: 一个数组，包含类别的名称。
# - `DESCR`: 一个字符串，包含数据集的描述。
# 
# 如果你想要查看数据集的描述，可以打印`iris.DESCR`。如果你想要访问数据或标签，可以使用`iris.data`和`iris.target`。如果你需要进一步的帮助或想要执行特定的数据分析或机器学习任务，请提供更多的信息或问题。

# `train_test_split()` 是一个常用的函数，用于将数据集划分为训练集和测试集。在Python中，`train_test_split()` 函数通常来自于 `sklearn.model_selection` 模块，用于机器学习任务中的数据集划分。下面是一个简单的示例代码：
# 
# ```python
# from sklearn.model_selection import train_test_split
# 
# # 假设有特征数据 X 和目标数据 y
# X = [[1, 2], [3, 4], [5, 6], [7, 8]]
# y = [0, 1, 0, 1]
# 
# # 将数据集划分为训练集和测试集
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# 
# # test_size 表示测试集的比例，random_state 用于设置随机种子，保证每次划分结果一致
# 
# print("训练集特征数据：", X_train)
# print("测试集特征数据：", X_test)
# print("训练集目标数据：", y_train)
# print("测试集目标数据：", y_test)
# ```
# 
# 在上面的示例中，我们首先导入 `train_test_split` 函数，然后定义了特征数据 `X` 和目标数据 `y`。接着使用 `train_test_split()` 函数将数据集划分为训练集和测试集，其中 `test_size` 参数表示测试集的比例，`random_state` 参数用于设置随机种子以确保结果的可重复性。
# 
# 通过 `train_test_split()` 函数，你可以方便地将数据集划分为训练集和测试集，以便进行机器学习模型的训练和评估。
# 
# `train_test_split()` 函数是用于将数据集划分为训练集和测试集的常用函数，通常用于机器学习任务中。该函数通常来自于 `sklearn.model_selection` 模块，是 scikit-learn 库中的一个功能。
# 
# `train_test_split()` 函数的常用参数包括：
# - `arrays`：需要划分的数据集，可以是特征数据、目标数据，或者同时包含特征数据和目标数据的元组或列表。
# - `test_size`：测试集的比例，可以是一个浮点数（表示比例）或整数（表示样本数量）。
# - `train_size`：训练集的比例，与 `test_size` 互补，如果不指定，则默认为训练集的剩余部分。
# - `random_state`：随机种子，用于控制数据集的随机划分，设置相同的随机种子可以保证每次划分结果一致。
# - `stratify`：指定目标数据，确保训练集和测试集中目标数据的分布比例与原始数据集中的分布比例相同。
# 
# 除了上述常用参数外，`train_test_split()` 函数还可以用于多个数据集的同时划分，支持按照指定的比例或样本数量划分数据集。
# 
# 在使用 `train_test_split()` 函数时，通常会将特征数据和目标数据分开传入，然后将返回的训练集和测试集特征数据、目标数据分别赋值给不同的变量，以便后续的模型训练和评估。
# 
# 总之，`train_test_split()` 函数是一个非常方便且常用的工具，可以帮助我们快速将数据集划分为训练集和测试集，为机器学习任务提供便利。

# In[ ]:


from sklearn.model_selection import train_test_split
# 利用scikit-learn库model_selection模块的train_test_split函数，把X和y数组随机拆分为30%的测试数据集（45个样本）和70%的训练数据集（105个样本）。
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=1,stratify=y)


# 请注意，train_test_split函数在分割数据集之前已经在内部对训练数据集进行了洗牌，否则，所有分类标签为0和1的样本都会被分到训练数据集，所有分类标签为2的45份样本数据都将被分到测试数据集。通过设置random_state参数，我们将为内部的伪随机数生成器提供一个固定的随机种子（random_state=1），该生成器用于在分割数据集之前进行洗牌。采用这样固定的random_state可以确保结果可重现。最后，我们通过定义stratify=y获得内置的分层支持。这种分层意味着调用train_test_split方法可以返回与输入数据集的分类标签相同比例的训练数据集和测试数据集。可以调用NumPy的bincount函数统计数组中每个值出现数，以验证数据：

# Splitting data into 70% training and 30% test data:

# `np.bincount()` 是 NumPy 中一个用于计算非负整数数组中每个元素出现次数的函数。该函数返回一个数组，数组的索引表示元素的取值，数组的值表示该元素在原始数组中出现的次数。需要注意的是，`np.bincount()` 函数要求输入的数组必须是非负整数数组。
# 
# 下面是一个简单的示例代码来演示 `np.bincount()` 的用法：
# 
# ```python
# import numpy as np
# 
# # 创建一个非负整数数组
# arr = np.array([0, 1, 1, 3, 2, 1, 2, 0, 1])
# 
# # 使用 np.bincount() 计算每个元素出现的次数
# counts = np.bincount(arr)
# 
# print(counts)
# ```
# 
# 在上面的示例中，我们首先导入 NumPy 库，然后创建了一个非负整数数组 `arr`。接着使用 `np.bincount()` 函数计算了数组中每个元素出现的次数，并将结果存储在 `counts` 中。最后打印输出了 `counts`。
# 
# 需要注意的是，`np.bincount()` 函数返回的数组长度取决于输入数组中的最大值加一，因此数组的索引对应着输入数组中的元素取值，数组的值对应着该元素在输入数组中出现的次数。
# 
# 总之，`np.bincount()` 是一个方便的函数，可以帮助我们快速统计非负整数数组中每个元素的出现次数，适用于各种统计和计数场景。

# In[ ]:


import numpy as np


# In[ ]:


# 创建一个非负整数数组
arr = np.array([0, 1, 1, 3, 2, 1, 2, 0, 1])

# 使用 np.bincount() 计算每个元素出现的次数
counts = np.bincount(arr)
counts


# In[ ]:


print('Labels count in y:', np.bincount(y))
print('Labels count in y_train:', np.bincount(y_train)) # 训练集 
print('Labels count in y_test:', np.bincount(y_test))


# 多机器学习和优化算法也需要进行特征缩放以获得最佳性能，正如在第2章的梯度下降示例中所看到的那样。在这里，使用scikit-learn的preprocessing模块的StandardScaler类来标准化特征：

# 
# 1. 首先，从 `sklearn.preprocessing` 模块中导入 `StandardScaler` 类。
# 
# 2. 创建一个 `StandardScaler` 类的实例 `sc`。
# 
# 3. 使用 `fit()` 方法对训练集特征数据 `X_train` 进行拟合，计算特征数据的均值和标准差，以便后续的标准化操作。
# 
# 4. 使用 `transform()` 方法对训练集特征数据 `X_train` 进行标准化处理，得到标准化后的训练集特征数据 `X_train_std`。
# 
# 标准化的过程可以简单描述为：对每个特征进行减去均值，然后除以标准差。这样可以使得数据的均值为0，标准差为1，从而消除不同特征之间的量纲影响，使得模型更加稳定和准确。
# 
# 在实际应用中，通常会先对训练集数据进行标准化处理，然后再对测试集数据使用相同的均值和标准差进行标准化，以保持数据的一致性。
# 
# 总之，通过使用 `StandardScaler` 类对数据进行标准化处理，可以提高模型的性能和训练效果，是机器学习中常用的数据预处理方法之一。

# In[ ]:


from sklearn.preprocessing import StandardScaler
sc=StandardScaler()
sc.fit(X_train)
X_train_std=sc.transform(X_train)
X_test_std=sc.transform(X_test)


# 利用前面的代码，我们可以加载preprocessing模块中的StandardScaler类，初始化一个新的StandardScaler对象，然后将其分配给变量sc。调用StandardScaler的fit方法对训练数据的每个特征维度估计参数μ（样本均值）和σ（标准差）进行估算。然后再调用transform方法，利用估计的参数μ和σ标准化训练数据。在标准化测试数据集时，要注意使用相同的缩放参数以确保训练数据集与测试数据集的数值具有可比性

# ## 训练感知器模型

# In[ ]:


from sklearn.linear_model import Perceptron

ppn = Perceptron(eta0=0.1, random_state=1)
ppn.fit(X_train_std, y_train)


# In[ ]:


y_pred=ppn.predict(X_test_std)
print(f'错误分类：{(y_test!=y_pred).sum()},占测试样本的比例：{(y_test!=y_pred).sum()/y_test.shape[0]}')


# In[ ]:


from sklearn.metrics import accuracy_score
print(f'预测准确率为：{accuracy_score(y_test,y_pred):.2f}')


# **Note**
# 
# - You can replace `Perceptron(n_iter, ...)` by `Perceptron(max_iter, ...)` in scikit-learn >= 0.19. The `n_iter` parameter is used here deliberately, because some people still use scikit-learn 0.18.

# In[ ]:


y_pred = ppn.predict(X_test_std)
print('Misclassified examples: %d' % (y_test != y_pred).sum())


# In[ ]:


from sklearn.metrics import accuracy_score
print('Accuracy: %.3f' % accuracy_score(y_test, y_pred))


# In[ ]:


print('Accuracy: %.3f' % ppn.score(X_test_std, y_test))


# In[11]:


from matplotlib.colors import ListedColormap
import matplotlib.pyplot as plt

# To check recent matplotlib compatibility
import matplotlib
from distutils.version import LooseVersion


def plot_decision_regions(X, y, classifier, test_idx=None, resolution=0.02):

    # setup marker generator and color map
    markers = ('s', 'x', 'o', '^', 'v')
    colors = ('red', 'blue', 'lightgreen', 'gray', 'cyan')
    cmap = ListedColormap(colors[:len(np.unique(y))])

    # plot the decision surface
    x1_min, x1_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    x2_min, x2_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx1, xx2 = np.meshgrid(np.arange(x1_min, x1_max, resolution),
                           np.arange(x2_min, x2_max, resolution))
    Z = classifier.predict(np.array([xx1.ravel(), xx2.ravel()]).T)
    Z = Z.reshape(xx1.shape)
    plt.contourf(xx1, xx2, Z, alpha=0.3, cmap=cmap)
    plt.xlim(xx1.min(), xx1.max())
    plt.ylim(xx2.min(), xx2.max())

    for idx, cl in enumerate(np.unique(y)):
        plt.scatter(x=X[y == cl, 0], 
                    y=X[y == cl, 1],
                    alpha=0.8, 
                    color=colors[idx],
                    marker=markers[idx], 
                    label=cl, 
                    edgecolor='black')

    # highlight test examples
    if test_idx:
        # plot all examples
        X_test, y_test = X[test_idx, :], y[test_idx]

        
        if LooseVersion(matplotlib.__version__) < LooseVersion('0.3.4'):
            plt.scatter(X_test[:, 0],
                        X_test[:, 1],
                        c='',
                        edgecolor='black',
                        alpha=1.0,
                        linewidth=1,
                        marker='o',
                        s=100, 
                        label='test set')
        else:
            plt.scatter(X_test[:, 0],
                        X_test[:, 1],
                        c='none',
                        edgecolor='black',
                        alpha=1.0,
                        linewidth=1,
                        marker='o',
                        s=100, 
                        label='test set')        


# Training a perceptron model using the standardized training data:

# In[12]:


X_combined_std = np.vstack((X_train_std, X_test_std))
y_combined = np.hstack((y_train, y_test))

plot_decision_regions(X=X_combined_std, y=y_combined,
                      classifier=ppn, test_idx=range(105, 150))
plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')

plt.tight_layout()
#plt.savefig('images/03_01.png', dpi=300)
plt.show()


# <br>
# <br>

# # Modeling class probabilities via logistic regression

# ...

# ### Logistic regression intuition and conditional probabilities

# In[13]:


import matplotlib.pyplot as plt
import numpy as np


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

z = np.arange(-7, 7, 0.1)
phi_z = sigmoid(z)

plt.plot(z, phi_z)
plt.axvline(0.0, color='k')
plt.ylim(-0.1, 1.1)
plt.xlabel('z')
plt.ylabel('$\phi (z)$')

# y axis ticks and gridline
plt.yticks([0.0, 0.5, 1.0])
ax = plt.gca()
ax.yaxis.grid(True)

plt.tight_layout()
#plt.savefig('images/03_02.png', dpi=300)
plt.show()


# In[14]:


Image(filename='images/03_03.png', width=500) 


# <br>
# <br>

# ### Learning the weights of the logistic cost function

# In[15]:


def cost_1(z):
    return - np.log(sigmoid(z))


def cost_0(z):
    return - np.log(1 - sigmoid(z))

z = np.arange(-10, 10, 0.1)
phi_z = sigmoid(z)

c1 = [cost_1(x) for x in z]
plt.plot(phi_z, c1, label='J(w) if y=1')

c0 = [cost_0(x) for x in z]
plt.plot(phi_z, c0, linestyle='--', label='J(w) if y=0')

plt.ylim(0.0, 5.1)
plt.xlim([0, 1])
plt.xlabel('$\phi$(z)')
plt.ylabel('J(w)')
plt.legend(loc='best')
plt.tight_layout()
#plt.savefig('images/03_04.png', dpi=300)
plt.show()


# In[16]:


class LogisticRegressionGD(object):
    """Logistic Regression Classifier using gradient descent.

    Parameters
    ------------
    eta : float
      Learning rate (between 0.0 and 1.0)
    n_iter : int
      Passes over the training dataset.
    random_state : int
      Random number generator seed for random weight
      initialization.


    Attributes
    -----------
    w_ : 1d-array
      Weights after fitting.
    cost_ : list
      Logistic cost function value in each epoch.

    """
    def __init__(self, eta=0.05, n_iter=100, random_state=1):
        self.eta = eta
        self.n_iter = n_iter
        self.random_state = random_state

    def fit(self, X, y):
        """ Fit training data.

        Parameters
        ----------
        X : {array-like}, shape = [n_examples, n_features]
          Training vectors, where n_examples is the number of examples and
          n_features is the number of features.
        y : array-like, shape = [n_examples]
          Target values.

        Returns
        -------
        self : object

        """
        rgen = np.random.RandomState(self.random_state)
        self.w_ = rgen.normal(loc=0.0, scale=0.01, size=1 + X.shape[1])
        self.cost_ = []

        for i in range(self.n_iter):
            net_input = self.net_input(X)
            output = self.activation(net_input)
            errors = (y - output)
            self.w_[1:] += self.eta * X.T.dot(errors)
            self.w_[0] += self.eta * errors.sum()
            
            # note that we compute the logistic `cost` now
            # instead of the sum of squared errors cost
            cost = -y.dot(np.log(output)) - ((1 - y).dot(np.log(1 - output)))
            self.cost_.append(cost)
        return self
    
    def net_input(self, X):
        """Calculate net input"""
        return np.dot(X, self.w_[1:]) + self.w_[0]

    def activation(self, z):
        """Compute logistic sigmoid activation"""
        return 1. / (1. + np.exp(-np.clip(z, -250, 250)))

    def predict(self, X):
        """Return class label after unit step"""
        return np.where(self.net_input(X) >= 0.0, 1, 0)
        # equivalent to:
        # return np.where(self.activation(self.net_input(X)) >= 0.5, 1, 0)


# <br>
# <br>

# In[17]:


X_train_01_subset = X_train_std[(y_train == 0) | (y_train == 1)]
y_train_01_subset = y_train[(y_train == 0) | (y_train == 1)]

lrgd = LogisticRegressionGD(eta=0.05, n_iter=1000, random_state=1)
lrgd.fit(X_train_01_subset,
         y_train_01_subset)

plot_decision_regions(X=X_train_01_subset, 
                      y=y_train_01_subset,
                      classifier=lrgd)

plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')

plt.tight_layout()
#plt.savefig('images/03_05.png', dpi=300)
plt.show()


# ### Training a logistic regression model with scikit-learn

# In[18]:


from sklearn.linear_model import LogisticRegression

lr = LogisticRegression(C=100.0, random_state=1, solver='lbfgs', multi_class='ovr')
lr.fit(X_train_std, y_train)

plot_decision_regions(X_combined_std, y_combined,
                      classifier=lr, test_idx=range(105, 150))
plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')
plt.tight_layout()
# plt.savefig('images/03_06.png', dpi=300)
plt.show()


# In[19]:


lr.predict_proba(X_test_std[:3, :])


# In[20]:


lr.predict_proba(X_test_std[:3, :]).sum(axis=1)


# In[21]:


lr.predict_proba(X_test_std[:3, :]).argmax(axis=1)


# In[22]:


lr.predict(X_test_std[:3, :])


# In[23]:


lr.predict(X_test_std[0, :].reshape(1, -1))


# <br>
# <br>

# ### Tackling overfitting via regularization

# In[24]:


Image(filename='images/03_07.png', width=700) 


# In[25]:


weights, params = [], []
for c in np.arange(-5, 5):
    lr = LogisticRegression(C=10.**c, random_state=1,
                            solver='lbfgs',
                            multi_class='ovr')
    lr.fit(X_train_std, y_train)
    weights.append(lr.coef_[1])
    params.append(10.**c)

weights = np.array(weights)
plt.plot(params, weights[:, 0],
         label='petal length')
plt.plot(params, weights[:, 1], linestyle='--',
         label='petal width')
plt.ylabel('weight coefficient')
plt.xlabel('C')
plt.legend(loc='upper left')
plt.xscale('log')
#plt.savefig('images/03_08.png', dpi=300)
plt.show()


# <br>
# <br>

# # Maximum margin classification with support vector machines

# In[26]:


Image(filename='images/03_09.png', width=700) 


# ## Maximum margin intuition

# ...

# ## Dealing with the nonlinearly separable case using slack variables

# In[27]:


Image(filename='images/03_10.png', width=600) 


# In[28]:


from sklearn.svm import SVC

svm = SVC(kernel='linear', C=1.0, random_state=1)
svm.fit(X_train_std, y_train)

plot_decision_regions(X_combined_std, 
                      y_combined,
                      classifier=svm, 
                      test_idx=range(105, 150))
plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_11.png', dpi=300)
plt.show()


# ## Alternative implementations in scikit-learn

# In[29]:


from sklearn.linear_model import SGDClassifier

ppn = SGDClassifier(loss='perceptron')
lr = SGDClassifier(loss='log')
svm = SGDClassifier(loss='hinge')


# <br>
# <br>

# # Solving non-linear problems using a kernel SVM

# In[30]:


import matplotlib.pyplot as plt
import numpy as np

np.random.seed(1)
X_xor = np.random.randn(200, 2)
y_xor = np.logical_xor(X_xor[:, 0] > 0,
                       X_xor[:, 1] > 0)
y_xor = np.where(y_xor, 1, -1)

plt.scatter(X_xor[y_xor == 1, 0],
            X_xor[y_xor == 1, 1],
            c='b', marker='x',
            label='1')
plt.scatter(X_xor[y_xor == -1, 0],
            X_xor[y_xor == -1, 1],
            c='r',
            marker='s',
            label='-1')

plt.xlim([-3, 3])
plt.ylim([-3, 3])
plt.legend(loc='best')
plt.tight_layout()
#plt.savefig('images/03_12.png', dpi=300)
plt.show()


# In[31]:


Image(filename='images/03_13.png', width=700) 


# <br>
# <br>

# ## Using the kernel trick to find separating hyperplanes in higher dimensional space

# In[32]:


svm = SVC(kernel='rbf', random_state=1, gamma=0.10, C=10.0)
svm.fit(X_xor, y_xor)
plot_decision_regions(X_xor, y_xor,
                      classifier=svm)

plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_14.png', dpi=300)
plt.show()


# In[33]:


from sklearn.svm import SVC

svm = SVC(kernel='rbf', random_state=1, gamma=0.2, C=1.0)
svm.fit(X_train_std, y_train)

plot_decision_regions(X_combined_std, y_combined,
                      classifier=svm, test_idx=range(105, 150))
plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_15.png', dpi=300)
plt.show()


# In[34]:


svm = SVC(kernel='rbf', random_state=1, gamma=100.0, C=1.0)
svm.fit(X_train_std, y_train)

plot_decision_regions(X_combined_std, y_combined, 
                      classifier=svm, test_idx=range(105, 150))
plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_16.png', dpi=300)
plt.show()


# <br>
# <br>

# # Decision tree learning

# In[35]:


Image(filename='images/03_17.png', width=500) 


# In[36]:


Image(filename='images/03_18.png', width=500) 


# <br>
# <br>

# ## Maximizing information gain - getting the most bang for the buck

# In[37]:


import matplotlib.pyplot as plt
import numpy as np


def gini(p):
    return p * (1 - p) + (1 - p) * (1 - (1 - p))


def entropy(p):
    return - p * np.log2(p) - (1 - p) * np.log2((1 - p))


def error(p):
    return 1 - np.max([p, 1 - p])

x = np.arange(0.0, 1.0, 0.01)

ent = [entropy(p) if p != 0 else None for p in x]
sc_ent = [e * 0.5 if e else None for e in ent]
err = [error(i) for i in x]

fig = plt.figure()
ax = plt.subplot(111)
for i, lab, ls, c, in zip([ent, sc_ent, gini(x), err], 
                          ['Entropy', 'Entropy (scaled)', 
                           'Gini impurity', 'Misclassification error'],
                          ['-', '-', '--', '-.'],
                          ['black', 'lightgray', 'red', 'green', 'cyan']):
    line = ax.plot(x, i, label=lab, linestyle=ls, lw=2, color=c)

ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15),
          ncol=5, fancybox=True, shadow=False)

ax.axhline(y=0.5, linewidth=1, color='k', linestyle='--')
ax.axhline(y=1.0, linewidth=1, color='k', linestyle='--')
plt.ylim([0, 1.1])
plt.xlabel('p(i=1)')
plt.ylabel('impurity index')
#plt.savefig('images/03_19.png', dpi=300, bbox_inches='tight')
plt.show()


# <br>
# <br>

# ## Building a decision tree

# In[38]:


from sklearn.tree import DecisionTreeClassifier

tree_model = DecisionTreeClassifier(criterion='gini', 
                                    max_depth=4, 
                                    random_state=1)
tree_model.fit(X_train, y_train)

X_combined = np.vstack((X_train, X_test))
y_combined = np.hstack((y_train, y_test))
plot_decision_regions(X_combined, y_combined, 
                      classifier=tree_model,
                      test_idx=range(105, 150))

plt.xlabel('petal length [cm]')
plt.ylabel('petal width [cm]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_20.png', dpi=300)
plt.show()


# In[39]:


from sklearn import tree

tree.plot_tree(tree_model)
#plt.savefig('images/03_21_1.pdf')
plt.show()


# <br>
# <br>

# In[40]:


from pydotplus import graph_from_dot_data
from sklearn.tree import export_graphviz

dot_data = export_graphviz(tree_model,
                           filled=True, 
                           rounded=True,
                           class_names=['Setosa', 
                                        'Versicolor',
                                        'Virginica'],
                           feature_names=['petal length', 
                                          'petal width'],
                           out_file=None) 
graph = graph_from_dot_data(dot_data) 
graph.write_png('tree.png') 


# In[41]:


Image(filename='images/03_21.png', width=600) 


# <br>
# <br>

# ## Combining weak to strong learners via random forests

# In[42]:


from sklearn.ensemble import RandomForestClassifier

forest = RandomForestClassifier(criterion='gini',
                                n_estimators=25, 
                                random_state=1,
                                n_jobs=2)
forest.fit(X_train, y_train)

plot_decision_regions(X_combined, y_combined, 
                      classifier=forest, test_idx=range(105, 150))

plt.xlabel('petal length [cm]')
plt.ylabel('petal width [cm]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_22.png', dpi=300)
plt.show()


# <br>
# <br>

# # K-nearest neighbors - a lazy learning algorithm

# In[43]:


Image(filename='images/03_23.png', width=400) 


# In[44]:


from sklearn.neighbors import KNeighborsClassifier

knn = KNeighborsClassifier(n_neighbors=5, 
                           p=2, 
                           metric='minkowski')
knn.fit(X_train_std, y_train)

plot_decision_regions(X_combined_std, y_combined, 
                      classifier=knn, test_idx=range(105, 150))

plt.xlabel('petal length [standardized]')
plt.ylabel('petal width [standardized]')
plt.legend(loc='upper left')
plt.tight_layout()
#plt.savefig('images/03_24.png', dpi=300)
plt.show()


# <br>
# <br>

# # Summary

# ...

# ---
# 
# Readers may ignore the next cell.

# In[45]:


get_ipython().system(' python ../.convert_notebook_to_script.py --input ch03.ipynb --output ch03.py')

