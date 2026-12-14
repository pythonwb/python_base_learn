import pandas as pd

# Read the data and convert the '数量' column to numeric, replacing non-numeric values with NaN
data = pd.read_excel(r'C:\Users\USER\OneDrive\py_learn\pythonProject1\答疑\示例文件\SQL每日库存.xlsx', index_col='日期')
data['数量'] = pd.to_numeric(data['数量'], errors='coerce')

# Fill NaN values with 0
data['数量'] = data['数量'].fillna(0)

# Create the DataFrame and pivot_table as before
df = pd.DataFrame(data)
pivot_table = df.pivot_table(index='日期', columns='产品', values='数量', fill_value=0)

# Calculate the change_table and handle the values as before
change_table = pivot_table.diff().fillna(0)
change_table = change_table.applymap(lambda x: '无变动' if x == 0 else ('新增产品' if x > 0 else ('售空' if pivot_table[x.idxmax()].iloc[-1] == 0 else ('增加' if x > 0 else '减少'))))

# Merge the columns to get the final result
result = pd.DataFrame({'变化': change_table.stack(), '变化数量': pivot_table.iloc[-1].sub(pivot_table.iloc[0]).fillna(0)}).reset_index()

print(result)
