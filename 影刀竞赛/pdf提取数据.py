import pdfplumber
import pandas as pd
# 打开 PDF 文件
with pdfplumber.open('报关单2.pdf') as pdf:
    # 选择要读取的页面（例如第一页）
    first_page = pdf.pages[0]

    # 提取页面中的表格数据
    table = first_page.extract_table()

    # 将提取的表格数据转换为 DataFrame
    df = pd.DataFrame(table[1:], columns=table[0])

# 打印提取的数据
print(df)
