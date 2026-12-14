import os
import requests

# 以登入QQ 空间为例


url = 'https://user.qzone.qq.com/100000000?_t_=0.00000000000000000'
Headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
          "Referer":"https://sycm.taobao.com/",
           "Cookie":os.environ.get('HTTP_COOKIE', '')}
response= requests.get(url,headers=Headers)
# 获取编码方式
print(response.encoding)
content = response.content.decode('utf-8')
print(content)

# 保存 html 文件
with open('qq空间.html', mode="w", encoding='utf-8') as f:
    f.write(content)

