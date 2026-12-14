import pandas as pd

# 读取Excel文件
file_path = r"./原始数据.xlsx"
df = pd.read_excel(file_path)
print(df)
# 过滤掉填写时长小于或等于120秒的问卷
df_filtered = df[df['填写时长（秒）'] > 120]

# 定义评分标准
weights = {
    '吸阻': {'吸阻刚合适': 4, '吸阻稍大':3,'吸阻稍小': 3, '吸阻太大':2,'吸阻太小': 2},
    '香气': {'香气量足且适宜': 30, '香气过浓/不足': 26, '感受不到': 22},
    '协调': {'本香与外加调香协调/本香与外加香协调': 8, '外加香浓度过高/本香过于突出/本香明显': 6},
    '干燥感': {'不干燥': 8, '稍有干燥': 6, '比较干燥': 4},
    '刺激性': {'无刺激': 10, '稍有刺激/比较刺激/略有刺激': 8, '有刺激': 6, '刺激较大': 4},
    '残留感': {'无残留': 20, '稍有残留': 16, '残留明显': 12}
}

# 计算总分
def calculate_score(row):
    score = 0
    for key, value in weights.items():
        if row[key] in value:
            score += value[row[key]]
    return score

df_filtered['总分'] = df_filtered.apply(calculate_score, axis=1)
print(df_filtered)
# 保存处理后的数据到新的Excel文件
output_path = './处理后的文件.xlsx'
df_filtered.to_excel(output_path, index=False)

print("数据处理完成，结果已保存。")