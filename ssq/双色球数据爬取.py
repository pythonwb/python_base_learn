#！user/bin/env python
# _*_ coding:utf-8 _*_
# _*_ author:taojinwnen _*_
import requests,collections,lxml,time
from lxml import etree
import pandas as pd
starttime = time.time()
def list_to_string(list):
    a = ' '.join(list)
columns = ['开奖日期', '期号', '红球', '蓝球']
data = {'开奖日期': '', '期号': '', '红球': '', '蓝球': ''}
data = collections.OrderedDict()  # 定义为有序字典
dates = []
ids = []
reds = []
blues = []
header = {'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.90 Safari/537.36'}
#尝试使用年份进行循环,该数据从2003年2月16日开始
for year in range(2024,2002,-1):
    url = 'https://kjh.55128.cn/ssq-history-{}.htm'.format(year)
    # 发送请求
    response = requests.get(url, headers=header)
    content = response.content.decode('utf-8')
    # 使用lxml的etree解析html文件
    html = etree.HTML(content)
    trs = html.xpath('//table/tbody/tr')
    shujus = len(html.xpath('//table/tbody/tr'))#查看tr的个数
    for shuju in range(1,shujus):
        #//table/tbody/tr[1]/td[1]/text() 开奖时间
        #//table/tbody/tr[1]/td[2]/text() 期数
        #//table/tbody/tr[1]/td[3]/span/text() 开奖号码
        date = html.xpath('//table/tbody/tr[{}]/td[1]/text()'.format(shuju))
        ISSUE = html.xpath('//table/tbody/tr[{}]/td[2]/text()'.format(shuju))
        number = html.xpath('//table/tbody/tr[{}]/td[3]/span/text()'.format(shuju))
        dates.append(' '.join(date)) #' '.join()方法将str类型的列表转换为字符串
        ids.append(' '.join(ISSUE))
        red = number[:6]
        blue = number[-1:]
        reds.append(' '.join(red))
        blues.append(' '.join(blue))
    data['开奖日期'] = dates
    data['期号'] = ids
    data['红球'] = reds
    data['蓝球'] = blues
df = pd.DataFrame(data,columns=columns)
print(df)
df.to_csv('ssq.csv',index=False)
endtime = time.time()
time = endtime - starttime
print("耗时：",time,"秒")