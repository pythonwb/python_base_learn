import re
import pandas as pd

df = pd.DataFrame(pd.Series(['磷酸铁理电池磷酸铁理电池', '磷酸铁理电池磷酸铁理电池',
                             '氢离子电池',
                             '物理电池',
                             '磷酸铁鲤电池'], index=range(5), name='测试'))
print(df)
df['new_col'] = df.测试.apply(lambda x: '包含' if re.search(r"(铁|磷酸)", x) else " ")
df['new_col2'] = df['测试'].apply(lambda x: '包含' if '铁' in x or '磷酸' in x else ' ')
df['new_col3'] = df['测试'].apply(lambda x: '包含' if pd.Series(x).str.contains('铁|磷酸').any() else ' ')

print(df)
