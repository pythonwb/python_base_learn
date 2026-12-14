import pandas as pd

temp_df = pd.read_excel("C:/Users/USER/OneDrive/py_learn/pythonProject1/答疑/示例文件/表头错误.xlsx",
                        header=[0, 1])  # 设置为两层表头

print(temp_df)
print(temp_df.columns)
#temp_df.columns = temp_df.columns.map(lambda x: " ".join(" " if 'Unnamed' in i else i for i in x))

#print(temp_df)


def header(x):
    # 如果复合列名(双层表头的列名)包含"Unnamed"就返回第一个,否则就保留原有的
    if "Unnamed" in x[1]:  #
        return x[0]
    else:
        return x[1]


temp_df.columns = [header(i) for i in temp_df.columns]
print(temp_df)
