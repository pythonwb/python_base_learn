import pandas as pd

# 模拟数据
data = {
    '省份': ['广东', '广东', '北京', '北京', '上海', '上海'],
    '城市': ['深圳', '广州', '北京', '朝阳', '上海', '黄浦'],
    '人口': [14000000, 12000000, 21500000, 10600000, 24000000, 14000000]
}

df = pd.DataFrame(data)

#
# # 按省份分组并写入不同的Sheet表
# with pd.ExcelWriter('output.xlsx') as writer:
#     grouped = df.groupby('省份')
#     for province, group in grouped:
#         group.to_excel(writer, sheet_name=province, index=False)

