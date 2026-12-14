from lxml import etree


text = \
"""
<tr class = "hots">
    <td class = "1">hot1</td>
    <td class = "2">hot2</td>
    <td class = "3">hot3</td>
    <td class = "4">hot4</td>
    <td class = "5">hot5</td>
    <td class = "6">爬虫</td>
</tr>
"""
# 将字符串转化为 html
html = etree.HTML(text)
print(html)
# 打印解析后的html 文档
result = etree.tostring(html)
print(result)
'''
b'<html><body><tr class="hots">\n   
 <td class="1">hot1</td>\n    
 <td class="2">hot2</td>\n    
 <td class="3">hot3</td>\n   
  <td class="4">hot4</td>\n    
  <td class="5">hot5</td>\n    
  <td class="6">&#29228;&#34411;</td>\n
  </tr>\n</body></html>'

'''
# 以中文正常显示的方法:
result = etree.tostring(html,encoding='utf-8').decode('utf8') # 先编码 再解码
print(result)
'''
<html><body><tr class="hots">
    <td class="1">hot1</td>
    <td class="2">hot2</td>
    <td class="3">hot3</td>
    <td class="4">hot4</td>
    <td class="5">hot5</td>
    <td class="6">爬虫</td>
</tr>
</body></html>


'''

# 导入并解析html文件 parse

html_test = etree.parse('test.html')
print(html_test)
result= etree.tostring(html_test,encoding='utf8').decode('utf8')
print(result)

# 当默认解析器无法完全解析html文件时采用自定义解析器

# note 自定义解析器
parse = etree.HTMLParser(encoding='utf8')
html_test = etree.parse('baidu.html',parser=parse)
result= etree.tostring(html_test,encoding='utf8').decode('utf8')
print(result)

