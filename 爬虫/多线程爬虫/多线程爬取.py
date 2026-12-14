import os
import time
import threading
from tqdm import tqdm
import requests
from lxml import etree

url = 'https://www.bqg90.com/book/511/'

html = requests.get(url).content.decode('utf-8')
html_rl = etree.HTML(html)

start_url = 'https://www.bqg90.com'

def get_toc(html_rl):
    toc_url_list = []
    toc_url = html_rl.xpath('//div[@class="listmain"]//dd[position()>1]/a/@href')

    for url in toc_url:
        if 'html' in url:
            toc_url_list.append(start_url + url)
    return toc_url_list

def get_article(html_rl):
    chapter_name = html_rl.xpath('//h1/text()')[0].replace("*","")
    text_block = ''.join(html_rl.xpath("//div[@class='content']/div[@id='chaptercontent']//text()"))
    return chapter_name, text_block

def save_txt(chapter, article):
    os.makedirs('遮天小说', exist_ok=True)
    with open(os.path.join('遮天小说', chapter + '.txt'), mode='w', encoding='utf-8') as f:
        f.write(article)

def crawl_and_save(chapter_url):
    tep_html = etree.HTML(requests.get(chapter_url).content.decode('utf-8'))
    chapter_name, text_block = get_article(tep_html)
    save_txt(chapter_name, text_block)

start_time = time.time()

# 创建多个线程来爬取和保存小说章节内容
threads = []
for chapter_url in get_toc(html_rl):
    t = threading.Thread(target=crawl_and_save, args=(chapter_url,))
    threads.append(t)
    t.start()

# 等待所有线程完成
for t in threads:
    t.join()

print(f'耗时:{time.time()-start_time}') # 耗时:9.568174600601196
