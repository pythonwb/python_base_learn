from tqdm import tqdm
import time
import pandas as pd

class Designer:
    def __init__(self, name, single_limit, total_limit):
        self.name = name
        self.single_limit = single_limit
        self.total_limit = total_limit
        self.today_assigned = 0
        self.total_assigned = 0

    def assign_task(self):
        if self.total_assigned >= self.total_limit:
            return False  # 分配已满
        if self.today_assigned >= self.single_limit:
            self.today_assigned = 0
            return True  # 重新开始分配
        else:
            self.today_assigned += 1
            self.total_assigned += 1
            return True  # 继续分配

def assign_tasks(df):
    designers = []
    for index, row in df.iterrows():
        designer = Designer(row['设计师'], row['单轮个数'], row['总单数'])
        designers.append(designer)

    tasks = 35
    current_designer_index = 0
    for _ in tqdm(range(tasks), desc="分配任务进度"):
        designer = designers[current_designer_index]
        if designer.assign_task():
            df.at[index, '今日已派单'] = df.at[index, '今日已派单'] + 1
            time.sleep(0.1)  # 模拟任务分配的耗时
        else:
            current_designer_index = (current_designer_index + 1) % len(designers)

    if all(designer.total_assigned >= designer.total_limit for designer in designers):
        print("分配已满")
    else:
        for designer in designers:
            print(f"设计师 {designer.name} 总共分配了 {designer.total_assigned} 个任务")

# 读取包含设计师信息的DataFrame
df = pd.read_excel('设计师任务分配表.xlsx', sheet_name='单数总单数不一致')

# 调用任务分配函数
assign_tasks(df)
print(df)
