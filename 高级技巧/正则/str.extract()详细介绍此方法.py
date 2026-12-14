"""
`.str.extract()` 是 Pandas 中的一个字符串处理方法，用于从字符串 Series 中提取匹配正则表达式的部分，并将它们作为新的列返回。
这个方法可以用于从文本数据中提取有用的信息，比如从字符串中提取出邮件地址、电话号码、日期等。

下面是 `.str.extract()` 方法的详细介绍：

### 语法


Series.str.extract(pat, flags=0, expand=True)

- `pat`：要匹配的正则表达式模式。
- `flags`：可选参数，用于指定正则表达式的标志。
- `expand`：如果为 True（默认值），则返回一个 DataFrame；如果为 False，则返回一个包含匹配的字符串的 Series。
"""
# 示例

# 假设有以下的数据：


import pandas as pd

data = {
    'text': ['Name: Alice', 'Name: Bob', 'Age: 25', 'Email: alice@example.com']
}

df = pd.DataFrame(data)
print(df)

# 我们可以使用 `.str.extract()` 方法从 `'text'` 列中提取出不同的信息：

# 提取姓名
df['name'] = df['text'].str.extract(r'Name: (\w+)')
print(df['text'].str.extract(r'Name: (\w+)'))
# 提取年龄
df['age'] = df['text'].str.extract(r'Age: (\d+)')

# 提取邮箱
df['email'] = df['text'].str.extract(r'Email: (\S+@\S+)')

# 这将会产生以下的 DataFrame：
'''

                   text    name  age               email
0            Name: Alice   Alice  NaN                 NaN
1              Name: Bob     Bob  NaN                 NaN
2                Age: 25     NaN   25                 NaN
3  Email: alice@example.com   NaN  NaN  alice@example.com
'''

'''
需要注意的是，`.str.extract()` 方法返回的是一个新的 Series 或 DataFrame，原始的数据列并没有被修改。
如果正则表达式中有捕获组（用括号 `()` 括起来的部分），那么这些捕获组的内容会成为新的列。如果没有捕获组，那么将会返回整个匹配的字符串。
总之，`.str.extract()` 方法在从文本数据中提取有用信息时非常有用，特别是当你需要按照一定的模式提取数据时。
'''
