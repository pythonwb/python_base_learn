import requests

# 参数解读
# r.status_code：响应状态码。
# ●　r.raw：原始响应体，
# 使用r.raw.read（）读取。
# ●　r.content：字节方式的响应体，需要进行解码。
# ●　r.text：字符串方式的响应体，会自动根据响应头部的字符编码进行解码。
# ●　r.headers：以字典对象存储服务器响应头，但是这个字典比较特殊，字典键不区分大小写，若键不存在，则返回None。
# ●　r.json（）：Requests中内置的JSON解码器。
# ●　r.raise_for_status（）：请求失败（非200响应），抛出异常。
# ●　r.url：获取请求链接。
# ●　r.cookies：获取请求后的cookies。
# ●　r.encoding：获取编码格式


url = 'https://www.baidu.com'
response = requests.get(url)

print(response)

# 获取响应码
print(response.status_code) # 200

print(type(response))

print(response.text)  # 打印的内容存在乱码需要指定格式

# 查询网页的解码方式
print(response.encoding) # ISO-8859-1

# 通过指定编码进行解码
content = response.content.decode('utf-8')
# 打印获取的html源码内容
print(content)