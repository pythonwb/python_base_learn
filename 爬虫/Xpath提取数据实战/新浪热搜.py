import requests
from lxml import etree

# 爬取新浪热搜以及热度值

url = 'https://weibo.com/newlogin?tabtype=search&gid=&openLoginLayer=0&url=https%3A%2F%2Fweibo.com%2F'
Header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }

response = requests.get(url, headers=Header)

print(response.status_code)
# 获取编码方式
print(response.encoding)
# 解码
# content = response.content.decode(response.encoding)
content = response.content.decode('ISO-8859-1')
print(content)
# 解码后发现乱码,需采用新的解析方式
# parse = etree.HTMLParser(response.encoding)
# html = etree.HTML(parse, response)
# print(html)
