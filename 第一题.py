import pandas as pd
import json

with open("D:\考试.json", encoding='UTF-8') as file:
    da = json.load(file)
#print(da)
# df = pd.json_normalize(da['data'], record_path=['上映年份','制片地区','导演','提交人','电影名称','票房','评分'])
# print(df)
# print(da[data])
df=pd.DataFrame(da['data'])
df['评分']=pd.to_numeric(df['评分'],errors='coerce')
df['票房']=df['票房'].astype('int')
df.to_excel('D:影刀考试.xlsx',index=False,sheet_name='原始数据')
print(df)

# 计算每个评分区间的票房总数
df['评分区间'] = pd.cut(df['评分'], bins=[i/2 for i in range(21)], labels=[i/2 for i in range(20)])
result = df.groupby('评分区间')['票房'].sum().reset_index()
print(result)

# 统计出每个导演的票房总数
result_d = df.groupby('导演')['票房'].sum().reset_index()



# 将统计结果写入到新增的Sheet页中
with pd.ExcelWriter('D:影刀考试.xlsx', engine='openpyxl', mode='a') as writer:
    result.to_excel(writer, sheet_name='评分统计结果', index=False)
    result_d.to_excel(writer, sheet_name='导演票房总数', index=False)
