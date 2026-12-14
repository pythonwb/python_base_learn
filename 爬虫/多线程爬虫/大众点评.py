import os
import requests

url = 'https://www.dianping.com/guangzhou/ch10'
header ={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
         'Referer':'https://account.dianping.com/',
         'Connection':'keep-alive'}
Cookies={'Cookie':os.environ.get('HTTP_COOKIE', '')}
html = requests.get(url,header,cookies=Cookies).content.decode('utf-8')
print(html)
# 暂定