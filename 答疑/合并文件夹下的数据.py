import pandas as pd
import os

path_files = r'E:\财务报表-自行整理版\自行下载数据\天猫国际店账单数据\交易账单'
os.chdir(path_files)
list_files = os.listdir(path_files)

file_name_lst = []
for folder in list_files:
    folder_path = os.path.join(path_files, folder)
    if os.path.isdir(folder_path):
        files_in_folder = [os.path.join(folder_path, file) for file in os.listdir(folder_path) if file.endswith('.xlsx')]
        file_name_lst.extend(files_in_folder)

t = []
for file in file_name_lst:
    #tmp_df = pd.read_excel(file,engine='openpyxl')
    tmp_df = pd.read_excel(file)

    if '计费金额合计(CNY)' in tmp_df.columns:
        tmp_df = tmp_df.rename(columns={'计费金额合计(CNY)': '计费金额'})
    tmp_df['表名'] = file
    t.append(tmp_df)

df = pd.concat(t)
df = df[['店铺名称', '服务产品', '计费金额', '费用项', '表名']]
df = df[~df.计费金额.isna()]
df.to_excel(r'E:\财务报表-自行整理版\自行下载数据\天猫国际店账单数据\合并的文件.xlsx', index=False)
print(df)
