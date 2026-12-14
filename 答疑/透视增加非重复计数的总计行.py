import pandas as pd

df = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\案例数据(1).xlsx')
print(df)
df = df.astype('str')
df['含税营业收入']=pd.to_numeric(df['含税营业收入'])

# 方法一:ETL思路拼接
# 先局部分组
temp_df = df.groupby(['品牌名称', '合同编号']).agg({'含税营业收入': 'sum', '计算期间': 'nunique'}).reset_index()
print(temp_df)
# 计算品牌小计
sum_total = df.groupby(['品牌名称']).agg({'含税营业收入': 'sum', '计算期间': 'count'}).reset_index()
# 计算总计
df['总计列'] = '总计'
print(df)
all_total = df.groupby(['总计列']).agg({'含税营业收入': 'sum', '计算期间': 'nunique'}).reset_index().rename({'总计列': '品牌名称'},axis=1)

# print(all_total)
# print(sum_total)
# 拼接排序
rs = pd.concat([temp_df, sum_total, all_total])
rs.fillna('汇总',inplace=True)
rs.set_index(['品牌名称','合同编号'],inplace=True)
rs.sort_index(inplace=True)

print(rs)

# 方法二:
gr_df = df.groupby(['品牌名称','合同编号']).agg({'含税营业收入':'sum','计算期间':'nunique'})

# 增加总计
gr_pivot = gr_df.pivot_table(index=['品牌名称','合同编号'],values=['含税营业收入','计算期间'],aggfunc='sum',margins=True,margins_name='总计')
# print(gr_pivot)

# 第三步 增加小计
temp = gr_pivot.groupby('品牌名称').apply(lambda x :x.pivot_table(index=['合同编号'],aggfunc='sum',margins_name='小计',margins=True))
# print(temp)

# 第四步 删除不必要的数据
rs_df = temp.query('合同编号!=""')
print(rs_df)