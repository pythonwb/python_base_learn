"""
案例:
    演示神经网络搭建流程.

深度学习案例的4个步骤:
    1. 准备数据.
    2. 搭建神经网络
    3. 模型训练
    4. 模型测试

神经网络搭建流程:
    1. 定义一个类, 继承: nn.Module
    2. 在__init__()方法中, 搭建神经网络.
    3. 在 forward()方法中,完成: 前向传播.


"""
import random

# 导包
import torch
import torch.nn as nn
from torchsummary import summary  # 计算模型参数,查看模型结构, pip install torchsummary -i https://mirrors.aliyun.com/pypi/simple/


# todo: 1.搭建神经网络, 即: 自定义继承 nn.Module
"""
搭建一个神经网络设计规则如下:
    1.第1个隐藏层:权重初始化采用标准化的xavier初始化激活函数使用sigmoid
    2.第2个隐藏层:权重初始化采用标准化的He初始化 激活函数采用relu
    3.out输出层线性层假若多分类，采用softmax做数据归一化
"""
class ModelDemo(nn.Module):
    # todo: 1.1 在init魔法方法中, 完成初始化: 父类成员, 及 神经网络搭建.
    def __init__(self):
        # 1 父类初始化
        super().__init__()
        # 第一个隐藏层
        self.linear1=nn.Linear(3,3)
        # 第二个隐藏层
        self.linear2=nn.Linear(3,2)
        #输出层
        self.output =nn.Linear(2,2)

        # 对隐藏层进行参数初始化设置 note :实践中并不需要写这部分,因为会默认设置好
        # 隐藏层1
        nn.init.xavier_normal_(self.linear1.weight)
        nn.init.zeros_(self.linear1.bias)

        # 隐藏层2
        nn.init.kaiming_normal_(self.linear2.weight)
        nn.init.zeros_(self.linear2.bias)


    # todo:完成前向传播的计算 输入层->隐藏层->输出层
    def forward(self, x):
        # 1.1 第1层 隐藏层计算: 加权求和 + 激活函数(Sigmoid)
        # 分解版写法.
        # x = self.linear1(x)     # 加权求和
        # x = torch.sigmoid(x)    # 激活函数

        # 合并版写法.
        x = torch.sigmoid(self.linear1(x))

        # 隐藏层2
        x=torch.relu(self.linear2(x))


        # 1.3 第3层 输出层计算: 加权求和 + 激活函数(Softmax)
        # dim=-1, 表示按行计算, 一条样本一条样本的处理.
        x = torch.softmax(self.output(x), dim=-1)

        return x

# TOdo 模型训练
def train():
    # 实例化模型
    model= ModelDemo()
    # 创建数据集
    # 设计随机数种子
    #torch.manual_seed(1)
    data = torch.randn(size=(5,3))
    print(f'data:{data}')
    print(f'data的数据形状为{data.shape}')
    print(f'data.requires_grad: {data.requires_grad}') # 是否进行梯队积计算 False
    # 训练模型
    output= model(data)                                 # 底层自动调用了 forward()方法, 进行 前向传播.
    print(f'out_put:{output}')
    print(f'output的数据形状为{output.shape}')
    print(f'data.requires_grad: {output.requires_grad}')  # 是否进行梯队积计算 True

    # 4. 计算 和 查看模型参数.
    print('=================== 计算模型参数 ===================')
    # 参1: (神经网络)模型对象, 参2: 输入数据维度(5行3列)
    summary(model, input_size=(5, 3))

    print('=================== 查看模型参数 ===================')
    for name, param in model.named_parameters():
        print(f'name: {name}')
        print(f'param: {param} \n')








# todo: 3.测试
if __name__ == '__main__':
    train()

