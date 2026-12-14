import pandas as pd
import time
from concurrent.futures import ThreadPoolExecutor
from tqdm import tqdm

def f(group):
    max_id = group['营销活动单号'].max()
    group['营销活动单号'] = max_id
    return group

df = pd.read_csv('./示例文件/分组加速优化.csv')

def apply_parallel(df_grouped, func, n_jobs=16):
    with ThreadPoolExecutor(max_workers=n_jobs) as pool:
        results = list(tqdm(pool.map(func, [group for name, group in df_grouped]), total=len(df_grouped)))
    return pd.concat(results)

stat_time = time.time()
df_gr = apply_parallel(df.groupby(['level_1','level_2','level_3']), f)
print(f"用时{time.time()-stat_time}")
print(df_gr)
