from lxml import etree

# 这个包主要是把提取到的字符串信息解析为html语言,然后再使用xpath语法去获取数据
text  = text = \
"""
<ul class="ullist" padding="1" spacing="1">
    <li>
        <div id="top">
            <span class="position" width="350">职位名称</span>
            <span>职位类别</span>
            <span>人数</span>
            <span>地点</span>
            <span>发布时间</span>
        </div>
        <div id="even">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=33824&amp;keywords=python&amp;tid=87&amp;lid=2218">python开发工程师</a>
            </span>
            <span>技术类</span>
            <span>2</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="odd">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=29938&amp;keywords=python&amp;tid=87&amp;lid=2218">python后端</a>
            </span>
            <span>技术类</span>
            <span>2</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="even">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=31236&amp;keywords=python&amp;tid=87&amp;lid=2218">高级Python开发工程师</a>
            </span>
            <span>技术类</span>
            <span>2</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="odd">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=31235&amp;keywords=python&amp;tid=87&amp;lid=2218">python架构师</a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="even">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=34531&amp;keywords=python&amp;tid=87&amp;lid=2218">Python数据开发工程师</a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="odd">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=34532&amp;keywords=python&amp;tid=87&amp;lid=2218">高级图像算法研发工程师</a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="even">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=31648&amp;keywords=python&amp;tid=87&amp;lid=2218">高级AI开发工程师</a>
            </span>
            <span>技术类</span>
            <span>4</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="odd">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=32218&amp;keywords=python&amp;tid=87&amp;lid=2218">后台开发工程师</a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="even">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=32217&amp;keywords=python&amp;tid=87&amp;lid=2218">Python开发（自动化运维方向）</a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
        <div id="odd">
            <span class="l square">
              <a target="_blank" href="position_detail.php?id=34511&amp;keywords=python&amp;tid=87&amp;lid=2218">Python数据挖掘讲师 </a>
            </span>
            <span>技术类</span>
            <span>1</span>
            <span>上海</span>
            <span>2018-10-23</span>
        </div>
    </li>
</ul>
"""
# 将字符串转换为html
html= etree.HTML(text)

# 通过xpath 获取数据

# 1. 获取所有的div标签

divs = html.xpath('//div')
print(divs)

# 遍历循环所有的div标签
for div in divs:
    # 将div 便签 转换为字符串
    d = etree.tostring(div,encoding='utf8').decode('utf8')
    print(d)
    print('*'*50)

# 2. 获取某个指定的div标签
# 获取标签
div = html.xpath('//div[2]')[0]
# 打印出标签内容
print(etree.tostring(div,encoding='utf8').decode('utf8'))

# 3.获取所有id='even'的div标签
# 获取标签
div_els = html.xpath('//div[@id="even"]')
print(div_els)
for Div in div_els:
    d = etree.tostring(Div,encoding='utf-8').decode('utf8')
    print(d)
    print('-'*88)


# 获取某个标签的属性值

# 回去属性值采用 "@"关键符号 表示某个标签下的某个属性
# 获取class属性
divs = html.xpath('//div/@class')
print(divs)
# 获取 href 属性
hrefs = html.xpath('//a/@href')
print(hrefs)

# 获取所有div中的职位信息

divs = html.xpath('//div')[1:]
works = []
for div in divs:
    work = {} # 新建一个空字典
    url_list = []
    job_list = []
    # 获取href
    url = div.xpath('.//a/@href')[0]  # 这是一种相对路径的写法,表示在//div标签下的简洁写法,xpath 提取出来的数据默认为一个列表形式,[0]是为了拿到具体数据
    # 获取a标签的文本信息
    job = div.xpath('.//a/text()')[0]
    # 获取工作类型
    work_type = div.xpath('.//span[2]/text()')[0]
    # 获取招聘人数
    number= div.xpath('.//span[3]/text()')[0]
    # 获取工作地点
    base = div.xpath('.//span[4]/text()')[0]
    # 获取发布期
    date = div.xpath('.//span[5]/text()')[0]
    work={'发布链接':url,
          "岗位名称":job,
          "招聘人数":number,
          "工作地点":base,
          "发布日期":date

    }
    works.append(work)




print(works)
# 转为dataframe
import pandas as pd


t=[]
for dic_w in works:
    tmf_df = pd.DataFrame(dic_w,index=dic_w.keys())
    t.append(tmf_df)

df=pd.concat(t)
print(df)






