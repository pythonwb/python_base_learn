import pandas as pd

# 读取数据
df = pd.read_excel('设计师任务分配表.xlsx', sheet_name='单数总单数不一致',
                   dtype={'设计师': str, '总单数': float, '单轮个数上限': float, '本轮派单': float,
                          '今日已派单': float})
df = df.fillna(0)

# 派发任务
total_tasks = 35  # 派发的总任务数

# 定义派发任务的函数
def distribute_tasks(total_tasks, df):
    designer_count = len(df)
    current_designer_index = 0  # 初始化当前设计师索引为0
    for _ in range(total_tasks):
        if current_designer_index >= designer_count:
            current_designer_index = 0  # 如果已经循环了一轮，重新从第一个设计师开始
        current_designer = df.at[current_designer_index, '设计师']
        if df.at[current_designer_index, '总单数'] > df.at[current_designer_index, '今日已派单']:
            # 剩余单数
            last_task=total_tasks
            # 分配任务给当前设计师
            tasks_to_assign = min(df.at[current_designer_index, '单轮个数上限'], df.at[current_designer_index, '总单数'] - df.at[current_designer_index, '今日已派单'])
            df.at[current_designer_index, '今日已派单'] += tasks_to_assign
            current_designer_index += 1
        else:
            current_designer_index += 1

    return df  # 返回修改后的数据框

# 调用函数并打印结果
result_df = distribute_tasks(total_tasks, df)
print(result_df)
