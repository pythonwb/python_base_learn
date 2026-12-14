import pandas as pd
df = pd.read_excel(r"C:\Users\USER\Downloads\工作-报告-地级市.xlsx")
df['预期目标'] = df['报告全文'].str.extract(r"(预期目标.+%)")
df['主要目标'] = df['报告全文'].str.extract(r"(主要目标.+%)")
df.to_excel("result.xlsx")
print(df)
