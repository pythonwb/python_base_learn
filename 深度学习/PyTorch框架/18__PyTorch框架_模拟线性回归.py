# 导入相关模块
import torch
from torch.utils.data import TensorDataset  # 构造数据集对象
from torch.utils.data import DataLoader  # 数据加载器
from torch import nn  # nn模块中有平方损失函数和假设函数
from torch import optim  # optim模块中有优化器函数
from sklearn.datasets import make_regression  # 创建线性回归模型数据集
import matplotlib.pyplot as plt  # 可视化

plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号



def create_dataset():
    # 1. 创建数据集对象.
    x, y, coef = make_regression(n_samples=100,n_features=1,noise=10,coef=True,bias=14.5,random_state=3)


    # 2.转换为张量对象
    x=torch.tensor(x,dtype=torch.float32)
    y=torch.tensor(y,dtype=torch.float32)
    return x,y,coef



def train(x, y, coef):
    # 1. 创建数据集对象. 把 tensor -> 数据集对象 -> 数据加载器.
    dataset = TensorDataset(x, y)
    # 2. 创建数据加载器对象.
    # 参1: 数据集对象, 参2: 批次大小, 参3: 是否打乱数据(训练集打乱, 测试集不打乱)
    dataloader = DataLoader(dataset, batch_size=16, shuffle=True)

    # 创建模型
    model = nn.Linear(1, 1)

    # 创建损失函数
    criterion = nn.MSELoss()

    # 创建优化器
    optimizer = optim.SGD(model.parameters(), lr=0.01)

    # 训练模型

    # 定义变量, 分别表示: 训练轮数, 每轮的(平均)损失值, 训练总损失值, 训练的样本数.
    epochs, loss_list, total_loss, total_sample = 100, [], 0.0, 0

    # 开始训练
    for epoch in range(epochs):
        # 6.3 每轮是分 批次 训练的, 所以从 数据加载器中 获取 批次数据.
        for train_x, train_y in dataloader:  # 7批(16, 16, 16, 16, 16, 16, 4)
            # 6.4 模型预测.
            y_pred = model(train_x)
            loss = criterion(y_pred, train_y.reshape(-1, 1))
            total_loss += loss.item()
            total_sample += 1
            optimizer.zero_grad()
            loss.sum ().backward()
            optimizer.step()


        # 把本轮的(平均)损失值, 添加到列表中.
        loss_list.append(total_loss / total_sample)

        # 7. 打印(最终的)训练结果.
        print(f'{epochs} 轮的平均损失分别为: {loss_list}')
        print(f'模型参数, 权重: {model.weight}, 偏置: {model.bias}')


    # 绘制损失曲线.
    plt.plot(range(epochs), loss_list)
    plt.title('损失值曲线变化图')
    plt.grid()
    plt.show()

    # 绘制预测值和真实值关系.
    plt.scatter(x, y)
    y_pred = torch.tensor(data=[v * model.weight + model.bias for v in x])
    y_true = torch.tensor(data=[v * coef + 14.5 for v in x])
    plt.plot(x, y_pred, color='red', label='预测值')
    plt.plot(x,y_true, color='green', label='真实值')
    plt.legend()# 图例
    plt.grid() # 绘制网格线
    plt.show()


if __name__ == '__main__':

    x, y, coef = create_dataset()
    train(x, y, coef)


