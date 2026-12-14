import requests
from lxml import etree

url = 'http://www.boxofficecn.com/the-red-box-office'
Headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'}
response = requests.get(url, headers=Headers)
print(response.status_code)
# 获取响应结果
content = response.content.decode('utf8')
print(content)

# 将读取并且解析为html对象

html_rl = etree.HTML(content)
# print(html_rl)
print(type(html_rl))

# 使用xpath获取结果


# 获取年份和国家的xpath数据
year_xpath = html_rl.xpath("//tr[contains(@class,'row-')]/td[@class='column-1']")

# 获取电影名称以及评分数据
move_name_xpath = html_rl.xpath("//tr[contains(@class,'row-')]/td[@class='column-2']")

# 上面的xpath可以写成"//tr[contains(@class,'row-')]/td[@class='column-{i}']"
data={'年份':[],'国家':[],'电影':[],'导演':[],'票房(万元)':[]}

for i in range(1, 4):

    x_path = html_rl.xpath(f"//tr[contains(@class,'row-')]/td[@class='column-{i}']")

    for j in x_path:
        # print(type(j))
        re = j.xpath('./text()')[0]
        #print(re)

# 设置一个空字典用来存放数据
# data={'年份':[],'国家':[],'电影':[],'导演':[],'票房(万元)':[]}
# year_lst =[]
# country_lst =[]
# for i in year_xpath:
#     year = i.xpath('./text()')[0][0:5].strip()
#     country =i.xpath('./text()')[0][5:].strip()
#     year_lst.append(year)
#     country_lst.append(country)
#
#
#
# data['年份']=year_lst
# data['国家']=country_lst
#
#
# print(data['国家'])

# 不断循环上面的操作就能提取出全部的数据

# 简易写法:
data = [[j.xpath('./text()')[0] for j in html_rl.xpath(f"//tr[contains(@class,'row-')]/td[@class='column-{i}']")] for i in range(1, 4)]
for row in data:

    print(row)





# # 方法二:
from bs4 import BeautifulSoup

# 使用Beautiful Soup解析HTML
soup = BeautifulSoup(content, 'html.parser')

# 找到所有的<tr>标签
movie_rows = soup.find_all('tr')

# 遍历每个<tr>标签，提取电影数据
for row in movie_rows:
    cells = row.find_all('td')
    if len(cells) >= 4:
        year = cells[0].text.strip()
        title = cells[1].text.strip()
        director = cells[2].text.strip()
        rating = cells[3].text.strip()
        print(year, title, director, rating)
