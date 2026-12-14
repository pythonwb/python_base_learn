import pandas as pd
import threading
from threading import Thread
import time
from tqdm import tqdm

def f(df):
    max_id = df['营销活动单号'].max()
    df['营销活动单号'] = max_id
    return df

df = pd.read_csv('./示例文件/分组加速优化.csv')

stat_time = time.time()
gr = df.groupby(['level_1', 'level_2', 'level_3'])
group_list = [group_df for group_name, group_df in gr]

p_lst = []
df_lst = []

for t in group_list:
    p = Thread(target=f, args=(t,))
    p_lst.append(p)

for p in p_lst:
    p.start()

for p in tqdm(p_lst, desc="Processing groups"):
    p.join()
    temp_df = p._target(*p._args, **p._kwargs)
    df_lst.append(temp_df)

res = pd.concat(df_lst)
print(f"用时{time.time() - stat_time}")
print(res)
