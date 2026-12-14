import requests
from lxml import etree

url = ' https://www.baidu.com'
Headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
}
#  打印响应结果
response = requests.get(url, headers=Headers)
print(response)

# 获取响应内容
content = response.content.decode('utf8')
# print(content)

# 将读取并且解析为html

html = etree.HTML(content)
print(html)
print(type(html))

# 获取百度首页的标题内容以及网页链接
# hao123  地图  贴吧  视频  图片  网盘   文库

# 获取所有的a 标签
a_list = html.xpath('//div[@class="s-top-left-new s-isindex-wrap"]/a')

# 遍历循环a 标签
dict_el = {}
for a in a_list:
    # 获取其文本内容
    text = a.xpath('./text()')[0]
    # print(text)
    # 获取href 属性,也就是其跳转链接
    href = a.xpath('./@href')[0]
    # print(href)
    dict_el[text]=href

print(dict_el)

