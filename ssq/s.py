import pandas as pd
import random
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

df = pd.read_csv('./ssq.csv')
print(df)
# 展开
df['红球'] = df.红球.str.split(" ")
print(df)
columns = df.columns
columns.insert(2, list(range(1, 33)))

# 创建新的列
for i in range(1, 34):
    columns_name = f"{i:02d}"
    df[columns_name] = df['红球'].apply(lambda x: 1 if str(i) in x else 0)

df['开奖日期'] = pd.to_datetime(df['开奖日期'], format="%Y-%m-%d")
df = df.sort_values(by='开奖日期', ascending=True)
df.reset_index(inplace=True, drop=True)
# print(df)

# 查看是否连号
# # 定义四个方向
# # 每个方向取4个值,
# dires={
#     lambda x,y:x+i for i in list(range(1,5))
# }
# 先看横是否连号
from collections import deque


def line_link(lst: list):
    lst.sort()
    # 建立一个队列来存储连号的号码
    queue = deque()  # 以第一个开始作为判断
    # 初始值
    for number in lst:
        for number2 in lst:
            if int(number) - int(number2) == 1:
                r = [number, number2]
                r.sort()
                queue.append(r)

    if len(queue) < 1:
        return False, None

    else:
        return True, queue


df['是否连号'] = df['红球'].apply(lambda x: line_link(x)[0])
df['连号号码'] = df['红球'].apply(lambda x: line_link(x)[1])
print(df)


# 统计最近 X 期出现连号的概率
def probability(df,x=None):

    if x is None:
        x=len(df)
    count_true = len(df.iloc[-x:][df['是否连号'] == True])
    print(count_true)
    probability_count = count_true / x
    return probability_count

print(probability(df,30))
print(df.columns)
print(df)

# 假设我们尝试预测红球
# 提取特征（这里简单地使用一些已有的列作为特征）
X = df[['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33']]
y = df[['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33']]

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建并训练随机森林模型
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 在测试集上进行预测
y_pred = model.predict(X_test)

# 计算预测数据与实际数据中红球的吻合度
def calculate_matching_percentage(actual, predicted):
    actual_set = set(actual)
    predicted_set = set(predicted)
    correct_count = len(actual_set.intersection(predicted_set))
    total_count = len(actual_set)
    return (correct_count / total_count) * 100

# 将预测结果和吻合度添加到新的数据框中，并将预测红球转换为列表形式
df_pred = pd.DataFrame({
    '实际红球': y_test.values.flatten().tolist(),
    '预测红球': [list(pred) for pred in y_pred]  # 转换为列表形式
})
df_pred['红球吻合度'] = df_pred.apply(lambda row: calculate_matching_percentage(row['实际红球'], row['预测红球']), axis=1)

print(df_pred)