import pandas as pd
import time

df = pd.read_csv('./示例文件/分组加速优化.csv')
# print(df)
print(df.shape)
stat_time = time.time()

# df_gr =df.groupby(['level_1','level_2','level_3']).apply(f)

df_2 = df.assign(max_营销活动单号=df.groupby(['level_1', 'level_2', 'level_3'])['营销活动单号'].transform('max'))

df3=df_2[df_2['max_营销活动单号']==df_2['营销活动单号']]
print(df3)
print(df3.shape)


print(f"用时{time.time() - stat_time}")
# print(df_gr)
