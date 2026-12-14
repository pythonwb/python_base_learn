import pandas as pd
from sklearn.linear_model import LinearRegression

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
# 假设我们尝试预测红球
# 提取特征（这里简单地使用一些已有的列作为特征）
X = df[['01', '02', '03', '04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33']]
y = df['红球']

