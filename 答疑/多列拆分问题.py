import pandas as pd

data = pd.read_excel('./示例文件/多列纵向拆分问题.xlsx', usecols=range(0, 6))
df = data.head(4)

print(df)
#
# df[list(df.columns[2:])] = df[list(df.columns[2:])].apply(lambda x: x.str.split(','))
# print(df)
# columns_to_explode = list(df.columns[2:])
# print(columns_to_explode)
# max_len = max(df[columns_to_explode].applymap(lambda x: len(str(x))).max())
# for col in columns_to_explode:
#     df[col] = df[col].apply(lambda x: x + [None] * (max_len - len(x)) if isinstance(x, list) else [None] * max_len)
# df = df.explode(columns_to_explode)
# print(df)
# 方法二:对维度进分组,然后遍历每一列把遍历的列当做Series进行炸开,把分组的维度当做索引,保证数据一致
# def q4(df):
#     print(
#         df
#         # .set_index('大区 渠道'.split())
#         .applymap(lambda x: f'[{x}]' if ',' in str(x) else x).
#         applymap(lambda x: eval(x) if ',' in x else x)
#         .groupby('大区', as_index=False)
#         .apply(lambda d:
#                d.apply(lambda c:
#                        c.explode(c.name)
#                            )
#                )
#         # c.explode.reset index(drop=True)
#         # .fillna()
#         # reset index()
#         .assign(
#             大区=lambda d: d['大区'].ffill(),
#             渠道=lambda d: d['渠道'].ffill()
#
#         )
#     )
#
#
# print(q4(df))
# 采用链式方法一步到位:
tmp = (
    df.applymap(lambda x: f'[{x}]' if ',' in str(x) else x)
    .applymap(lambda x: eval(x) if ',' in str(x) else x)
    .groupby('大区', as_index=False)
    .apply(lambda d: d.apply(lambda c: c.explode(c.name)))
    .assign(大区=lambda d: d['大区'].ffill(), 渠道=lambda d: d['渠道'].ffill())
)


# 拆分
t = df.applymap(lambda x: f'[{x}]' if ',' in str(x) else x).applymap(lambda x: eval(x) if ',' in str(x) else x)

print(t)
print('*' * 80)

# 分组后的对象
gr = df.applymap(lambda x: f'[{x}]' if ',' in str(x) else x).applymap(
    lambda x: eval(x) if ',' in str(x) else x).groupby('大区', as_index=False)
print('*' * 80)
print(gr.get_group('A'))
gr_A = gr.get_group('A')
print('*' * 80)
# 对每一列进行拆分,分组
explode_A = gr_A.apply(lambda x: x.explode(x.name))
print(explode_A)
print('*' * 80)
gr_apply = gr.apply(lambda d: d.apply(lambda c: c.explode(c.name)))
print(gr)
print(gr_apply)
print('*' * 80)
print(tmp)
