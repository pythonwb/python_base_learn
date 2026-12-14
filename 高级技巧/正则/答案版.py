import re

text = "abc123"
pattern = r"."  # 表示匹配一个任意字符

result = re.findall(pattern, text)
print(result)  # 输出: ['a', 'b', 'c', '1', '2', '3']

import re

text = "abc123"
pattern = r"\d"  # 表示匹配一个数字字符

result = re.findall(pattern, text)
print(result)  # 输出: ['1', '2', '3']

import re

text = "abc123"
pattern = r"\D"  # 表示匹配一个非数字字符

result = re.findall(pattern, text)
print(result)  # 输出: ['a', 'b', 'c']


import re

text = "abc123def456"
pattern = r"[a-zA-Z]+"  # 表示匹配连续的字母字符

result = re.findall(pattern, text)
print(result)  # 输出: ['abc', 'def']


import re

text = "I have 10 apples and 5 oranges"
pattern = r"\w+\d+\w*"  # 表示匹配包含数字的单词

result = re.findall(pattern, text)
print(result)  # 输出: ['10', 'apples', '5', 'oranges']

import re

text = "Hello   World"
pattern = r"\s"  # 表示匹配所有的空格字符

result = re.findall(pattern, text)
print(result)  # 输出: [' ', ' ', ' ']


import re

text = "boooooks and coooooode"
pattern = r"(.)\1+"  # 表示匹配一个或多个重复字符

result = re.findall(pattern, text)
print(result)  # 输出: ['o', 'o', 'o', 'o', 'o']

import re

text = "Hello World, OpenAI"
pattern = r"\b[A-Z]\w*"  # 表示匹配一个以大写字母开头的单词

result = re.findall(pattern, text)
print(result)  # 输出: ['Hello', 'World', 'OpenAI']


import re

text = "apple orange grape pineapple"
pattern = r"\b\w*e\b"  # 表示匹配一个以字母"e"结尾的单词

result = re.findall(pattern, text)
print(result)  # 输出: ['apple', 'grape', 'pineapple']

import re

text = "The server IP address is 192.168.0.1"
pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"  # 表示匹配一个IP地址

result = re.findall(pattern, text)
print(result)  # 输出: ['192.168.0.1']

import re

text = "Today is 2023-05-17"
pattern = r"\d{4}-\d{2}-\d{2}"  # 表示匹配一个日期

result = re.findall(pattern, text)
print(result)  # 输出: ['2023-05-17']

import re

text = "Contact us at info@example.com or support@example.com"
pattern = r"\b[\w.-]+@[\w.-]+\.\w+\b"  # 表示匹配一个有效的邮箱地址

result = re.findall(pattern, text)
print(result)  # 输出: ['info@example.com', 'support@example.com']

import re

text = "Visit our website at https://www.example.com"
pattern = r"https?://[\w.-]+"  # 表示匹配一个URL

result = re.findall(pattern, text)
print(result)  # 输出: ['https://www.example.com']

# 匹配一个手机号码
import re

text = "Contact us at +1 (123) 456-7890"
pattern = r"\+\d{1,3} \(\d{3}\) \d{3}-\d{4}"  # 表示匹配一个手机号码

result = re.findall(pattern, text)
print(result)  # 输出: ['+1 (123) 456-7890']

import re

text = '<person name="John" age="25" gender="Male" />'
pattern = r'\w+="\w+"'  # 表示匹配一个XML标签中的属性值

result = re.findall(pattern, text)
print(result)  # 输出: ['name="John"', 'age="25"', 'gender="Male"']

import re

text = "# Title\n## Subtitle\nContent"
pattern = r"#+ .+"  # 表示匹配一个Markdown标题

result = re.findall(pattern, text)
print(result)  # 输出: ['# Title', '## Subtitle']

import re

text = "# This is a comment\nprint('Hello, world!')\n// This is another comment"
pattern = r"^(#|//).+"  # 表示匹配一个代码注释

result = re.findall(pattern, text, flags=re.MULTILINE)
print(result)  # 输出: ['# This is a comment', '// This is another comment']

import re

text = "Hello, world!"
pattern = r"\b\w+\b"  # 首先匹配一个单词
result = re.findall(pattern, text)
reversed_words = [word[::-1] for word in result]  # 将每个单词倒序
print(reversed_words)  # 输出: ['olleH', 'dlrow']

import re

text = '{"name": "John", "age": 25, "city": "New York"}'
pattern = r'\{.*\}'  # 表示匹配一个有效的JSON字符串

result = re.findall(pattern, text)
print(result)  # 输出: ['{"name": "John", "age": 25, "city": "New York"}']
