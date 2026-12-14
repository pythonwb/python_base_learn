import PyPDF2
import re

import pandas as pd


def split_text(text):
    # 使用正则表达式将文本按照字母和数字与中文的连接处进行分割
    pattern = re.compile(r'(?<=[a-zA-Z0-9])(?=[\u4e00-\u9fa5])|(?<=[\u4e00-\u9fa5])(?=[a-zA-Z0-9])')
    split_text = pattern.split(text)

    return split_text
# 打开 PDF 文件
pdf_file = open('test.pdf', 'rb')

# 创建一个 PDF 文件阅读器对象
pdf_reader = PyPDF2.PdfReader(pdf_file)

# 获取 PDF 文件的总页数
num_pages = len(pdf_reader.pages)

# 读取每一页的文本内容
for page_num in range(num_pages):
    page = pdf_reader.pages[page_num]
    text = page.extract_text()
    # print(text)
    # print('*'*88)
text=text.replace('\n',"")
print(text[41:])
text_lst = text[43:].split('\n')
data_lst = [split_text(i) for i in text_lst][0]
print(data_lst)
print(len(data_lst))
df_dict= {'编号':[],'类型':[]}
for index , da in enumerate(data_lst):
    # print(index)
    if (index+1)%2==0:
        df_dict['类型'].append(da)
    else:
        df_dict['编号'].append(da)

print(df_dict)


df =pd.DataFrame(df_dict)
print(df)
# 关闭 PDF 文件
pdf_file.close()
# print(len('1136五、不作为分组规则的疾病诊断和手术操作列表1、不作为分组规则的疾病诊断列表'))