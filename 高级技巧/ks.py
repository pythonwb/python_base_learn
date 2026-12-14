import pandas as pd

da = pd.read_excel(r"D:\影刀考试数据表格.xlsx")
print(da)

df = da['年份\t电影\t导演\t票房（万元）'].str.split('\\t', expand=True)

print(type(df))

df.columns = ['上映年份', '电影', '导演', '票房']
df['评分'] = df['电影'].str.extract(r'(\d.\d)', expand=True)
# df['票房'] = df['票房'].str.extract(r'(\d+)', expand=True)
# df[[1,2]]= df['电影'].str.extract(r'(([\u4e00-\u9fa5]+\d+.+))',expand=True)
# df[1]= df['电影'].str.extract(r'(?<=\(\)))',expand=True)
# df['电影']= df['电影'].str.extract(r'(.*?)\（',expand=True)
df['电影']= df['电影'].str.extract(r'(.*?)（',expand=True)
df['提交人'] = '明心'

print(df)
