import os
import requests

# 登入前的页面
# 获取登入链接
url1 = "https://accounts.douban.com/passport/login"
# 配置请求头

Header ={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
         "Refere":url1,
         }
# 配置账号密码信息
data = {'name': os.environ['DOUBAN_USERNAME'],
        'password': os.environ['DOUBAN_PASSWORD']}
# 模拟登入
ssesion = requests.session()
ssesion.post(url1,data,headers=Header)
response = ssesion.get("https://movie.douban.com/",headers=Header)
content = response.content.decode('utf8')
# 获取相应的内容
print(content)
with open ('豆瓣电影.html', "w", encoding='utf8') as f:
    f.write(content)