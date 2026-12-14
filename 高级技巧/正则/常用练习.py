import re

# 匹配一个任意字符
text = "abc123"
result = re.findall(r".", text)
print(result)

# 输出: ['a', 'b', 'c', '1', '2', '3']

# 匹配一个数字字符
text = "abc123"
result = re.findall(r"\d", text)
print(result)

# 输出: ['1', '2', '3']


# 匹配一个非数字字符
text = "abc123"
result = re.findall(r"\D", text)
print(result)

# 输出: ['a', 'b', 'c']


# 匹配连续的字母字符
text = "abc123def456"
result = re.findall(r"[a-z]+", text)
print(result)

# 输出: ['abc', 'def']


# 匹配包含数字的单词

text = "I have 10 apples and 5 oranges"
result = re.findall(r"(\d+ [a-z]+)", text)
print(result)
# 输出: ['10 apples', '5 oranges']


# 匹配小数数字
text = '25,129.85'
result = re.sub(r',', '', text)
print(result)





text = "Hello   World"
result = re.findall(r"\W", text)  # 匹配非打印字符
print(result)

# 输出: [' ', ' ', ' ']


# 匹配一个或多个重复字符
text = "boooooks and coooooode"
result = re.findall(r"(.)\1", text)  # 错误
print(result)

# 输出: ['o', 'o', 'o', 'o', 'o']


# 匹配一个以大写字母开头的单词
text = "Hello World, OpenAI"
result = re.findall(r"(\b[A-Z][a-z]*)", text)  # \b：表示单词的边界，匹配单词的开头或结尾位置
print(result)

# 输出: ['Hello', 'World', 'OpenAI']


# 匹配一个以字母"e"结尾的单词
text = "apple orange grape pineapple"
result = re.findall(r"\b\w*e\b", text)  # \b：表示单词的边界，匹配单词的开头或结尾位置
print(result)

# 输出: ['apple', 'grape', 'pineapple']


# 匹配一个IP地址

text = "The server IP address is 192.168.0.1"
result = re.findall(r"\d{1,3}.\d{1,3}\d{1,3}.\d{1,3}.\d{1,3}", text)
print(result)

# 输出: ['192.168.0.1']


# 匹配一个日期

text = "Today is 2023-05-17"
result = re.findall(r"\d{1,4}-\d{1,2}-\d{1,2}", text)
print(result)

# 输出: ['2023-05-17']


text = "Contact us at info@example.com or support@example.com"
# 匹配一个有效的邮箱地址
result = re.findall(r"\b\w+@\w+.\w+\b", text)
print(result)

# 输出: ['info@example.com', 'support@example.com']

# 匹配一个URL

text = "Visit our website at https://www.example.com"
result = re.findall(r"\bhttps:?//[.\w\b]*", text)
result2 = re.findall(r"https\D+", text)
print(result2)
print(result)

# 输出: ['https://www.example.com']

# 匹配一个手机号码
import re

text = "Contact us at +1 (123) 456-7890"
result = re.findall(r"\+\d \(\d{1,3}\) \d{1,3}-\d{4}", text)  # 此处有特殊字符 要用"\"进行转义
print(result)
# 输出: ['+1 (123) 456-7890']

# 匹配一个XML标签中的属性值
text = '<person name="John" age="25" gender="Male" />'
result = re.findall(r'\w+="\w+"', text)
print(result)
# 输出: ['name="John"', 'age="25"', 'gender="Male"']

# 匹配一个Markdown标题
text = "# Title\n## Subtitle\nContent"
result = re.findall(r"#+.+",text)
print(result)

# 输出: ['# Title', '## Subtitle']

# 匹配一个代码注释
text = "# This is a comment\n('Hello, world!')\n// This is another comment"

# 输出: ['# This is a comment', '// This is another comment']


# 匹配单词并倒序
text = "Hello, world!"
# 首先匹配一个单词

# 将每个单词倒序
# 输出: ['olleH', 'dlrow']

# 匹配一个有效的JSON字符串
text = '{"name": "John", "age": 25, "city": "New York"}'

# 输出: ['{"name": "John", "age": 25, "city": "New York"}']

# 匹配快递名称
text = "买家已退货:邮政快递包裹(987191758848)"
result = re.findall(r":(.*包裹)",text)
print(result)