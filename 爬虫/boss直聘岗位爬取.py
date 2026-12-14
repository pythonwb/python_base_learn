import os
import requests
from lxml import etree

base_url ='https://www.zhipin.com/wapi/zpgeek/search/joblist.json?scene=1&query=%E8%B4%A2%E5%8A%A1&city=101280100&experience=&payType=&partTime=&degree=&industry=&scale=&stage=&position=&jobType=&salary=&multiBusinessDistrict=&multiSubway=&page=1&pageSize=30'
ck ={'Cookie':os.environ.get('HTTP_COOKIE', '')}
ck2={'Cookie':os.environ.get('HTTP_COOKIE', '')}
Header ={'Use-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0',
         'Accept-Language':'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
         'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7'}
html_str = requests.get(base_url,headers=Header,cookies=ck).content.decode('utf-8')

print(html_str)
# data={'scene':1,'query':'财务','city':'101280100','page':'1','pageSize':30}
# session = requests.session()
# response = session.post(base_url,data,headers=Header)
# htm_text=response.text
# print(htm_text)