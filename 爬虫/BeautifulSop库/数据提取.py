# 假设有这么一个字符串
text = \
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

from bs4 import BeautifulSoup


# 核心函数介绍
#
# find()与find_all()的不同点如下。
# · find_all()返回的是BeautifulSoup Tag对象组成的列表，如果没有找到任何满足要求的标签，就会返回空列表。
# · find()返回的是一个BeautifulSoup Tag对象，如果有多个符合条件的HTML标签，则返回第1个对象，如果找不到就会返回None
# fnd_all()与find()的参数完全相同，以find_all()为例来说明
# note find_all( name , attrs , recursive , text , **kwargs )

# · name就是HTML的标签名，类似于body、div、ul、li。· attrs参数的值是一个字典，字典的Key是属性名，字典的Value是属性值，例如：
#    attrs={'class': 'useful'} 这种写法，class就不需要加下划线
# recursive的值为True或者False，当它为False的时候，BS4不会搜索子标签。
# · text可以是一个字符串或者是正则表达式，用于搜索标签里面的文本信息，因此，要寻找所有以“我需要”开头的信息，还可以使用下面的写法：
# content = soup.find_all(text=re.compile(’我需要’))
# for each in content:
#     print(each.string)
# · **kwargs表示Key=Value形式的参数。这种方式也可以用来根据属性和属性值进行搜索。
# 这里的Key是属性，Value是属性值。在这里如果需要搜索HTML标签的class属性，
# 就需要写成“class_”。大多数情况下，参数与标签配合使用，但是有时候如果属性值非常特殊，也可以省略标签，只用属性：
# find_all('div', id='test')
# find_all(class_='iamstrange')
# 这种写法也支持正则表达式
# content = soup.find_all(class_=re.compile('iam'))
# for each in content:
#     print(each.string)

# 案例演示


# 实例化BeautifulSoup 对象
sop = BeautifulSoup(text, 'lxml')
# 提取数据

# 获取所有的div标签
divs = sop.find_all('div')
# print(divs)  # bs4提取的结果不是一个列表,而是通过print解析出了一个列表结果
# 输出的结果为一个列表,每一个div标签都是列表的子元素
print(type(divs))  # <class 'bs4.element.ResultSet'>
for d in divs:
    print(d)
    print("*" * 60)

# 获取指定的div标签,
# 获取第二个div标签
div = sop.find_all('div')[1]  # 类似列表的切片
print("*" * 60)
# 将结果保存,强制转为列表
div_lst = list(sop.find_all('div'))
print(type(div_lst))  # <class 'list'>
# 获取第二个到第十个
div = list(sop.find_all('div'))[1:10]
# 获取指定属性的标签
# find_all('标签','属性')
print("*" * 60)
# 获取id="even"的div标签
# 方法一:
divs = sop.find_all('div', id="even")
# 多属性
divs = sop.find_all('div', attrs={id: "even", 'class': "l square"})
spans = sop.find_all('span', attrs={'class': 'position', 'width': '350'})

print(divs)
# 获取span标签下,id='odd'
spans = sop.find_all('span', id='odd')
# 方法二
divs = sop.find_all('div', attrs={'id': "even"})  # 采用字典的形式进行传参
for div in divs:
    print(div)

# 错误示例
# divs= sop.find_all('div',id="even",'class'="l square"})
# class 关键字是Python的关键字,应该改写为class_,或者采用字典传参可以避免这个问题
divs = sop.find_all('div', id="even", class_="l square")
spans = sop.find_all('span', attrs={'class': 'position', 'width': '350'})  # 此处的class为字符

# 获取标签下面的属性值

# 获取a标签下面的属性值
# 方法一:通过下表获取
a_list = sop.find_all('a')
for a in a_list:
    href = a['href']
    print(href)
    print("*" * 60)

# 方法二:
# 利用attrs参数提取
for a in a_list:
    href = a.attrs['href']
    print(href)

print('-' * 50)

# note 在 BeautifulSoup 中，当你使用 .string 来提取一个标签的内容时，它会返回该标签内的纯文本内容，而不包括标签本身。
#  在这个例子中，<a> 标签内的文本内容就是 python开发工程师，因此使用 .string 可以提取出这段字符串。
#
# 需要注意的是，如果 <a> 标签内还包含了其他标签，那么使用 .string 只能提取出直系子节点的文本内容，如果需要提取所有子节点的文本内容，可以使用 .get_text() 方法。
# 获取所有的职位信息
# note 方法一
works = []
divs = list(sop.find_all('div'))[1:]
for div in divs:
    # print(div)
    # print(type(div))  # <class 'bs4.element.Tag'> ,此时的div还是一个实例化对象,依然可以调用find_all方法
    # 获取职位信息
    position = div.find_all('a')[0].string  # 拿出列表中的第一个元素,通过.string方法获取文本内容
    # print(position)
    # 获取职位类型
    category = div.find_all('span')[1].string
    # print(category)
    # 获取招聘人数
    nums = div.find_all('span')[2].string
    # 获取就职地区
    bases = div.find_all('span')[3].string
    # 时间
    date = div.find_all('span')[4].string
    # print(position, category, nums, bases, date)
    # 将数据存储到临时字典中
    positions = {'position': position, 'category': category, 'nums': nums, 'bases': bases, 'date': date}
    works.append(positions)

print(works)
import pandas as pd

df_position = pd.DataFrame(works)
print(df_position)

print('-' * 50)
# note 方法二
# 观察发现所有的数据都在div标签下面
works2 = []
for div in sop.find_all('div'):
    data = list(div.stripped_strings)  # .stripped_strings 去除非打印字符,这样就能一次性职位信息
    # print(data)
    works2.append(data)

print(works2)
# 转为df
df = pd.DataFrame(works2[1:], columns=works2[0])
print(df)
