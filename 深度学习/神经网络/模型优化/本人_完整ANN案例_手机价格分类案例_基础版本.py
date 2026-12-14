"""
案例:
    ANN(人工神经网络)案例: 手机价格分类案例.

背景:
    基于手机的20列特征 -> 预测手机的价格区间(4个区间), 可以用机器学习做, 也可以用 深度学习做(推荐)

ANN案例的实现步骤:
    1. 构建数据集.
    2. 搭建神经网络.
    3. 模型训练.
    4. 模型测试.
"""

# 导包
import torch                                    # PyTorch框架, 封装了张量的各种操作
from torch.utils.data import TensorDataset      # 数据集对象.   数据 -> Tensor -> 数据集 -> 数据加载器
from torch.utils.data import DataLoader         # 数据加载器.
import torch.nn as nn                           # neural network, 封装了神经网络的各种操作
import torch.optim as optim                     # 优化器
from sklearn.model_selection import train_test_split    # 训练集和测试集的划分
import matplotlib.pyplot as plt                 # 绘图
import numpy as np                              # 数组(矩阵)操作
import pandas as pd                             # 数据处理
import time                                     # 时间模块

from torchsummary import summary


# todo 1. 定义函数, 构建数据集.
def create_dataset():
    # 1. 加载csv文件数据集.
    data = pd.read_csv('./data/手机价格预测.csv')
    # print(f'data: {data.head()}')
    # print(f'data: {data.shape}')    # (2000, 21)

    # 2. 获取x特征列 和 y标签列.
    x, y = data.iloc[:, :-1], data.iloc[:, -1]
    # print(f'x: {x.head()}, {x.shape}')  # (2000, 20)
    # print(f'y: {y.head()}, {y.shape}')  # (2000, )

    # 3. 把特征列转成浮点型.
    x = x.astype(np.float32)
    # 划分训练集与测试集
    x_train, X_test, y_train, y_test = train_test_split(x, y, random_state=23)

    # 把数据集封装成 张量数据集.  思路: 数据 -> 张量Tensor -> 数据集TensorDataSet -> 数据加载器DataLoader
    train_dataset = TensorDataset(torch.tensor(x_train.values), torch.tensor(y_train.values))
    test_dataset = TensorDataset(torch.tensor(X_test.values), torch.tensor(y_test.values))
    print(f'train_dataset: {train_dataset}, test_dataset: {test_dataset}')

    # 6. 返回结果                         20(充当 输入特征数)     4(充当 输出标签数)
    return train_dataset, test_dataset, x_train.shape[1], len(np.unique(y))


# todo 2. 搭建神经网络.
class PhonePriceModel(nn.Module):
    def __init__(self, input_dim, output_dim):  # 输入: 20, 输出: 4
        super().__init__()

        # 搭建隐藏层
        # 暂时先搭建2层看看
        self.linear1 =nn.Linear(input_dim,10)

        self.linear2 =nn.Linear(10,5)

        # 输出层
        self.output = nn.Linear(5,output_dim)

    def forward(self,x):
        # 构建线性矩阵计算
        # 第一层
        x=self.linear1(x)
        x=torch.relu(x)

        # 第二层
        x=torch.sigmoid(self.linear2(x))

        # 输出层

        # 2.3 输出层: 加权求和 + 激活函数(softmax)  -> 这里只需要做 加权求和.
        # 正常写法,需要使用softmax, 但是此处因为使用了 多分类交叉熵损失函数 CrossEntropyLoss() 替代
        # CrossEntropyLoss() = softmax() + 损失计算
        # TODO: 注意：如果使用 CrossEntropyLoss，这里不需要 softmax！
        # CrossEntropyLoss 内部会自动处理 softmax
        # x = torch.softmax(self.output(x), dim=1)
        x = self.output(x)

        return x




# todo 3. 模型训练.
def train(train_dataset, input_dim, output_dim):

    # 1. 创建数据加载器, 流程: 数据 -> 张量 -> 数据集 -> 数据加载器
    # 参1: 数据集对象(1600条), 参2: 每批次的数据条数, 参3: 是否打乱数据(训练集: 打乱, 测试集: 不打乱)
    train_loader=DataLoader(train_dataset,20,shuffle=True)
    # 2. 创建神经网络模型.
    ann_model = PhonePriceModel(input_dim,output_dim)
    # 3. 定义损失函数, 因为是多分类, 这里用的是: 多分类交叉熵损失函数.
    criterion=nn.CrossEntropyLoss()
    # 4. 创建优化器对象.
    optimizer=optim.SGD(ann_model.parameters(),lr=0.01  )  # 这里使用随机梯度下降的方法 ,model.parameters() 返回的是模型中所有可学习的参数。

    # 5. 模型训练.
    # 5.1 定义变量, 记录训练的 总轮数.
    epoch=100
    for i in range(epoch):
        # 定义变量记录训练的批次数次数和损失
        batch_num, total_loss = 0, 0.0
        # 定义变量, 表示训练开始的时间.
        start = time.time()
        # 准备训练
        for x,y in train_loader:
           # note 切换训练模式.
            ann_model.train()
            # 开始训练
            y_pred = ann_model(x)
           # 计算损失.
            loss = criterion(y_pred, y)
            # 反向传播更新参数
            # 梯度清零
            optimizer.zero_grad()
           # 反向传播
            loss.backward()
            # 参数更新
            optimizer.step()

           # 5.2.8 累加损失值.
            total_loss += loss.item()  # 把本轮的每批次(16条)的 平均损失累计起来. 第1批次的平均损失 + 第2批次的平均损失 + ...
            batch_num += 1
           # 5.2.4 至此, 本轮训练结束, 打印训练信息.
        print(f'epoch: {i + 1}, loss: {total_loss / batch_num:.4f}, time: {time.time() - start:.2f}s')

    # 训练完成,保存模型
    # 6. 走到这里, 说明多轮训练结束, 保存模型(参数)
    # 参1: 模型对象的参数(权重矩阵, 偏置矩阵)  参2: 模型保存的文件名.
    # print(f'\n\n模型的参数信息: {model.state_dict()}\n\n')
    torch.save(ann_model.state_dict(), 'model/phone.pth')  # 后缀名用: pth, pkl, pickle均可.


# todo 4.模型评估

def evaluate(test_dataset, input_dim, output_dim):
    # 加载模型
    # 1. 创建神经网络分类对象.
    model = PhonePriceModel(input_dim, output_dim)
    # 2. 加载模型参数.
    model.load_state_dict(torch.load('model/phone.pth'))

    # 3. 创建测试集的 数据加载器对象.
    # 参1: 数据集对象(400条), 参2: 每批次的数据条数, 参3: 是否打乱数据(训练集: 打乱, 测试集: 不打乱)
    test_loader = DataLoader(test_dataset, batch_size=8, shuffle=False)

    # 4. 定义变量, 记录预测正确的样本个数.
    correct = 0
    for x,y in test_loader:
        model.eval()
        # 5.2 模型预测.
        y_pred = model(x)
        print(f'y_pred: {y_pred}')  # [[0分类概率, 1分类概率, 2分类概率, 3分类概率], [...]...]

        # 5.3 根据加权求和, 得到类别, 用argmax()获取最大值对应的下标, 就是类别.
        y_pred = torch.argmax(y_pred, dim=1)  # dim=1 表示逐行处理.
        print(f'y_pred: {y_pred}')  # [第1条数据的预测分类, ...]
        print(f'y: {y}')
        correct += (y_pred == y).sum()

    print(f'正确个数为{correct},准确率为{correct/len(test_dataset):.4f}') # 正确个数为236,准确率为0.4720




if __name__ == '__main__':
    # 1. 准备数据集.
    train_dataset, test_dataset, input_dim, output_dim = create_dataset()
    print(f'训练集 数据集对象: {train_dataset}')
    print(f'测试集 数据集对象: {test_dataset}')
    print(f'输入特征数: {input_dim}')    # 20
    print(f'输出标签数: {output_dim}')   # 4

    #2. 构建神经网络模型.
    model = PhonePriceModel(input_dim, output_dim)
    #计算模型参数
    #参1: 模型对象. 参2: 输入数据的形状(批次大小, 输入特征数), 每批16条, 每条20列特征
    summary(model, input_size=(16, input_dim))

    #3. 模型训练
    train(train_dataset, input_dim, output_dim)

    # 4. 模型测试.
    evaluate(test_dataset, input_dim, output_dim)



