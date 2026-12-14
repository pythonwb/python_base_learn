import os
import requests

url = 'https://www.baidu.com/s'
key_word = {'ws':'番茄'}
# 配置请求头
Headers ={'User-Agent':
             'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
          ,"Referer":"https://baike.baidu.com/link?url=R7qVQfyMJU8rdjfqnoyAypn0Q5GOnu7g0LoZ6h9yJMiZ82D_iNZ-2AQJ1Wuw_vb5SU37iDSvDQ1xaH3pYm4Pr2Ohh2G3oTctEwAwt2IDHge"}

Cookies ={'Cookie':os.environ.get('HTTP_COOKIE', '')}


# response = requests.get(url,params=key_word,headers=Headers,cookies=Cookies)
response = requests.get(url,params=key_word,headers=Headers,cookies=Cookies)
content = response.content.decode('utf-8')
print(response)
print(content)
