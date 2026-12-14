import polars as pl
import time


# def f(df):
#     max_id = df['营销活动单号'].max()
#     df['营销活动单号'] = max_id
#     return df


df = pl.read_csv('./示例文件/分组加速优化.csv')
# print(df)
stat_time = time.time()

df_gr =df.group_by(['level_1','level_2','level_3']).agg(pl.col('营销活动单号').max())

print(f"用时{time.time() - stat_time}")
print(df_gr)
