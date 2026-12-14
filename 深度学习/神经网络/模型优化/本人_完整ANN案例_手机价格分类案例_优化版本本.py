"""
案例:
    ANN(人工神经网络) 案例：手机价格分类案例 - 全面优化版本.

优化策略:
    1. 数据标准化 (StandardScaler)
    2. Adam 优化器替代 SGD
    3. 动态调整学习率
    4. BatchNorm 加速收敛
    5. Dropout 防止过拟合
    6. 更深的网络结构
    7. 多种评估指标 (准确率、F1、AUC 等)

目标:
    将准确率从 0.4720 提升到 0.85+
"""

# 导包
import torch
from torch.utils.data import TensorDataset, DataLoader
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
import time

# TODO: 新增：设置中文字体，消除警告
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']  # 设置中文黑体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题


# todo 1. 定义函数，构建数据集 - 添加数据标准化.
def create_dataset():
    # 1. 加载 csv 文件数据集.
    data = pd.read_csv('./data/手机价格预测.csv')
    print(f'原始数据形状：{data.shape}')

    # 2. 获取 x 特征列 和 y 标签列.
    x, y = data.iloc[:, :-1], data.iloc[:, -1]

    # 3. 把特征列转成浮点型.
    x = x.astype(np.float32)

    # TODO: 新增：数据标准化（非常重要！）
    scaler = StandardScaler()
    x = scaler.fit_transform(x)
    print(f'数据标准化完成，均值接近 0，方差接近 1')

    # 4. 划分训练集与测试集.
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=23, stratify=y
    )

    # 5. 把数据集封装成 张量数据集.
    train_dataset = TensorDataset(
        torch.tensor(x_train, dtype=torch.float32),
        torch.tensor(y_train.values, dtype=torch.long)
    )
    test_dataset = TensorDataset(
        torch.tensor(x_test, dtype=torch.float32),
        torch.tensor(y_test.values, dtype=torch.long)
    )

    print(f'训练集大小：{len(train_dataset)}, 测试集大小：{len(test_dataset)}')

    # 6. 返回结果.
    return train_dataset, test_dataset, x_train.shape[1], len(np.unique(y)), scaler


# todo 2. 搭建神经网络 - 优化版本.
class OptimizedPhonePriceModel(nn.Module):
    def __init__(self, input_dim, output_dim):
        super().__init__()

        # TODO: 使用 Sequential 构建更清晰的网络结构
        self.network = nn.Sequential(
            # 第 1 层：输入 -> 512
            nn.Linear(input_dim, 512),
            nn.BatchNorm1d(512),  # BatchNorm 加速收敛
            nn.ReLU(),
            nn.Dropout(0.3),  # Dropout 防止过拟合

            # 第 2 层：512 -> 256
            nn.Linear(512, 256),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.Dropout(0.3),

            # 第 3 层：256 -> 128
            nn.Linear(256, 128),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Dropout(0.2),

            # 第 4 层：128 -> 64
            nn.Linear(128, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Dropout(0.2),

            # 第 5 层：64 -> 32
            nn.Linear(64, 32),
            nn.BatchNorm1d(32),
            nn.ReLU(),

            # 输出层：32 -> 4
            nn.Linear(32, output_dim)
            # 注意：这里不需要激活函数，CrossEntropyLoss 会处理
        )

    def forward(self, x):
        return self.network(x)


# todo 3. 模型训练 - 优化版本.
def train(train_dataset, input_dim, output_dim):
    # 1. 创建数据加载器.
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)

    # 2. 创建神经网络模型.
    model = OptimizedPhonePriceModel(input_dim, output_dim)

    # 3. 定义损失函数.
    criterion = nn.CrossEntropyLoss()

    # TODO: 使用 Adam 优化器替代 SGD
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    # TODO: 添加学习率调度器
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode='min', factor=0.5, patience=5
    )

    # 4. 模型训练.
    epochs = 150
    best_loss = float('inf')
    history = {'loss': [], 'lr': []}

    print('\n=== 开始训练 ===')
    for epoch in range(epochs):
        model.train()
        total_loss, batch_num = 0.0, 0
        start = time.time()

        for x, y in train_loader:
            # 前向传播
            y_pred = model(x)
            loss = criterion(y_pred, y)

            # 反向传播
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            total_loss += loss.item()
            batch_num += 1

        avg_loss = total_loss / batch_num
        history['loss'].append(avg_loss)
        history['lr'].append(optimizer.param_groups[0]['lr'])

        # 学习率调整
        scheduler.step(avg_loss)

        # 保存最佳模型
        if avg_loss < best_loss:
            best_loss = avg_loss
            torch.save(model.state_dict(), 'model/phone_最佳.pth')

        if (epoch + 1) % 10 == 0:
            print(f'Epoch {epoch + 1}/{epochs}, Loss: {avg_loss:.4f}, '
                  f'Time: {time.time() - start:.2f}s, LR: {optimizer.param_groups[0]["lr"]:.6f}')

    # 保存最终模型
    torch.save(model.state_dict(), 'model/phone_优化.pth')
    print(f'\n训练完成！最佳损失：{best_loss:.4f}')

    # 绘制损失曲线
    plt.figure(figsize=(12, 4))
    plt.subplot(1, 2, 1)
    plt.plot(history['loss'])
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.title('训练损失曲线')
    plt.grid(True)

    plt.subplot(1, 2, 2)
    plt.plot(history['lr'])
    plt.xlabel('Epoch')
    plt.ylabel('Learning Rate')
    plt.title('学习率变化')
    plt.grid(True)

    plt.tight_layout()
    plt.savefig('model/训练过程.png', dpi=300)
    print('训练过程图已保存为：model/训练过程.png')


# todo 4. 模型评估 - 详细版本.
def evaluate(test_dataset, input_dim, output_dim):
    # 1. 创建模型并加载最佳参数.
    model = OptimizedPhonePriceModel(input_dim, output_dim)
    model.load_state_dict(torch.load('model/phone_最佳.pth'))

    # 2. 创建测试集数据加载器.
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

    # 3. 收集所有预测和真实标签.
    all_preds = []
    all_labels = []

    model.eval()
    with torch.no_grad():
        for x, y in test_loader:
            y_pred = model(x)
            y_pred_class = torch.argmax(y_pred, dim=1)

            all_preds.extend(y_pred_class.cpu().numpy())
            all_labels.extend(y.cpu().numpy())

    # 4. 计算多种评估指标.
    accuracy = accuracy_score(all_labels, all_preds)
    f1_weighted = f1_score(all_labels, all_preds, average='weighted')
    f1_macro = f1_score(all_labels, all_preds, average='macro')

    print('\n' + '=' * 50)
    print('=== 模型评估结果 ===')
    print('=' * 50)
    print(f'准确率 (Accuracy): {accuracy:.4f}')
    print(f'F1-Score (Weighted): {f1_weighted:.4f}')
    print(f'F1-Score (Macro): {f1_macro:.4f}')
    print('=' * 50)

    # 5. 打印分类报告.
    print('\n分类报告:')
    print(classification_report(all_labels, all_preds, digits=4))

    # 6. 绘制混淆矩阵.
    plt.figure(figsize=(8, 6))
    cm = confusion_matrix(all_labels, all_preds)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['类别 0', '类别 1', '类别 2', '类别 3'],
                yticklabels=['类别 0', '类别 1', '类别 2', '类别 3'])
    plt.xlabel('预测标签')
    plt.ylabel('真实标签')
    plt.title('混淆矩阵')
    plt.tight_layout()
    plt.savefig('model/混淆矩阵.png', dpi=300)
    print('混淆矩阵已保存为：model/混淆矩阵.png')
    plt.show()

    return accuracy


# todo 5. 测试
if __name__ == '__main__':
    print('=' * 50)
    print('手机价格分类案例 - 全面优化版本')
    print('=' * 50)

    # 1. 准备数据集.
    train_dataset, test_dataset, input_dim, output_dim, scaler = create_dataset()

    # 2. 训练模型.
    train(train_dataset, input_dim, output_dim)

    # 3. 评估模型.
    accuracy = evaluate(test_dataset, input_dim, output_dim)

    print('\n' + '=' * 50)
    print(f'优化完成！最终准确率：{accuracy:.4f}')
    print(f'相比原始版本 (0.4720) 提升了：{(accuracy - 0.4720) * 100:.2f}%')
    print('=' * 50)
