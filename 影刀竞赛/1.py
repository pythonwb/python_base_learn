import pandas as pd

# 创建包含设计师信息的DataFrame
data = {
    '设计师': ['A', 'B', 'C', 'D'],
    '单轮个数': [1, 1, 2, 2],
    '总单数': [12, 10, 3, 10],
    '今日已派单': [0, 0, 0, 0]
}

df = pd.DataFrame(data)

# 模拟派发任务
tasks = 100
current_designer_index = 0
while tasks > 0:
    designer = df.iloc[current_designer_index]
    if designer['总单数'] - designer['今日已派单'] >= designer['单轮个数']:
        df.at[current_designer_index, '今日已派单'] += designer['单轮个数']
        tasks -= designer['单轮个数']
    else:
        tasks -= (designer['总单数'] - designer['今日已派单'])
        df.at[current_designer_index, '今日已派单'] = designer['总单数']
    current_designer_index = (current_designer_index + 1) % len(df)

if all(df['总单数'] == df['今日已派单']):
    print("分配已满")
else:
    print(df)
