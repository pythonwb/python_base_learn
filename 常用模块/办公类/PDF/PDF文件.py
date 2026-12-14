import pdfplumber

# 打开pdf文件
with pdfplumber.open('抖音运营sop整理.pdf') as pdf:
    for i in pdf.pages:         # 遍历每一页,建立一个页的对象
        # print(type(i))          # <class 'pdfplumber.page.Page'>
        print(i.extract_text()) # 获取页面内容
        print(f"{'-'*10},第{i.page_number}页内容读取完毕")