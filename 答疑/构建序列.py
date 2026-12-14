import pandas as pd
import numpy as np
import re

df = pd.read_excel("C:/Users/USER/OneDrive/py_learn/pythonProject1/答疑/示例文件/求助——构建序列.xlsx", skiprows=5,
                   usecols=['编码', '章节名称'])
df.dropna(inplace=True)
print(df)
data = list(zip(df.编码, df.章节名称))

import re


def expand_codes(code, chapter_name):
    codes = re.findall(r'([A-Z])(\d+)-([A-Z])(\d+)', code)  # 提取编码的起始和结束
    if len(codes) > 0:
        expanded_codes = []
        for start_prefix, start_num, end_prefix, end_num in codes:
            start_num = int(start_num)
            end_num = int(end_num)
            for num in range(start_num, end_num + 1):
                expanded_codes.append(f"{start_prefix}{num:02d}")  # 根据规则生成展开后的编码
            expanded_codes.append(f"{end_prefix}{end_num + 1:02d}")  # 添加最后一个编码的下一个编码
        return expanded_codes, [chapter_name] * len(expanded_codes)
    else:
        return [code], [chapter_name]


# 示例
codes = list(zip(df.编码, df.章节名称))
expanded_codes = []
expanded_chapter_names = []
for code, chapter_name in codes:
    expanded = expand_codes(code, chapter_name)
    expanded_codes.extend(expanded[0])
    expanded_chapter_names.extend(expanded[1])

# 创建DataFrame
data = {"编码": expanded_codes, "章节名称": expanded_chapter_names}
end_df = pd.DataFrame(data)

# 打印DataFrame
print(df)

end_df = pd.DataFrame(data)

# 打印DataFrame
print(end_df)

end_df.to_excel('D:\序列构建.xlsx')
