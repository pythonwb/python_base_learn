import os
import time
from threading import Thread
from tqdm import tqdm
import requests
import urllib
from lxml import etree

url = 'https://www.bqg90.com/book/511/'

html = requests.get(url).content.decode('utf-8')
# print(html)

# 将获取的内容解析为html对象
html_rl = etree.HTML(html)

# toc_url = html_rl.xpath('//div[@class="listmain"]/dl/dd[position()>1]/a/@href')
# print(toc_url)
# print(html_rl)
# 提取出章节标签的网址,并保存在列表之中

# 观察发现数据位于 <a>标签之中
# 采用xpath 获取a标签的网址信息
# 编写一个函数获取全部的章节网址
# 前置网址
start_url = 'https://www.bqg90.com'


def get_toc(html_rl):
    """
    获取每一章链接，储存到一个列表中并返回
    :param html_rl: 目录页的网页对象
    :return: 每章链接
    """
    toc_url_list = []
    toc_url = html_rl.xpath('//div[@class="listmain"]//dd[position()>1]/a/@href')

    for url in toc_url:
        if 'html' in url:
            toc_url_list.append(start_url + url)
    return toc_url_list


# 编写一个函数用来获取正文信息
def get_article(html_rl):
    """
    :param html_rl:
    :return: 章节名,正文内容字典构成的列表
    """
    # content_lst =[]
    # contetn_dic ={}
    # 获取章节名

    chapter_name = html_rl.xpath('//h1/text()')[0].replace("*", "")

    # 获取正文内容
    text_block = ''.join(html_rl.xpath("//div[@class='content']/div[@id='chaptercontent']//text()"))

    # contetn_dic[chapter_name]=text_block
    # content_lst.append(contetn_dic)
    return chapter_name, text_block


# 保存文件

def save_txt(chapter, article):
    """
    :param chapter: 章节名
    :param article: 正文
    :return:
    """
    # 判断文件夹是否存在
    os.makedirs('遮天小说', exist_ok=True)  # 如果不存在就创建
    with open(os.path.join('遮天小说', chapter + '.txt'), mode='w', encoding='utf-8') as f:
        f.write(article)
    return None


# 爬取并保存
def crawl_and_save(chapter_url):
    tep_html = etree.HTML(requests.get(chapter_url).content.decode('utf-8'))
    chapter_name, text_block = get_article(tep_html)
    save_txt(chapter_name, text_block)


# 开始执行首先尝试单线程
start_time = time.time()
for i in tqdm(get_toc(html_rl)):
    # 遍历每一个章节的链接
    crawl_and_save(i)
print(f'耗时:{time.time() - start_time}')  # 耗时:1510.2731080055237

# 尝试使用多线程爬取
start_time = time.time()
threads_lst = []
for chapter_url in get_toc(html_rl):
    t = Thread(target=crawl_and_save, args=(chapter_url,))
    threads_lst.append(t)
    t.start()

for t in tqdm(threads_lst):
    t.join()

print(f'耗时:{time.time() - start_time}')


