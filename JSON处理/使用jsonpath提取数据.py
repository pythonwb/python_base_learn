# 在Python中，JSONPath是一种用于在JSON数据中定位和提取特定部分的表达式语言。它类似于XPath对XML的作用，可以帮助我们在复杂的JSON结构中定位到我们需要的数据。
#
# JSONPath语法包括以下几种常见的表达式：

# 1. `$`：表示根节点。
#
# 2. `.`：表示当前节点。
#
# 3. `..`：表示递归下降，用于查找当前节点下的所有子孙节点。
#
# 4. `*`：通配符，表示所有的子节点。
#
# 5. `[]`：用于筛选数组元素或对象属性。
#
# 6. `()`：用于表达式分组。

# 下面是一些常见的JSONPath表达式示例：
#
# - `$.store.book[0].title`：表示从根节点开始，选择store下的book数组的第一个元素的title属性。
#
# - `$.store.book[*].author`：表示从根节点开始，选择store下的book数组中所有元素的author属性。
#
# - `$.store.book[?(@.price < 10)]`：表示从根节点开始，选择store下的book数组中价格小于10的元素。
#
# 在Python中，我们可以使用`jsonpath-ng`库来实现JSONPath的功能。`jsonpath-ng`库提供了对JSONPath表达式的解析和执行功能，可以帮助我们在Python中使用JSONPath来定位和提取JSON数据中的特定部分。
#
# 下面是一个简单的示例，演示了如何在Python中使用`jsonpath-ng`库来执行JSONPath表达式：
#
# ```python
import json
from jsonpath import jsonpath
import pandas as pd

# 示例JSON数据
data = {
    "store": {
        "book": [
            {
                "title": "Book 1",
                "author": "Author 1",
                "price": 10
            },
            {
                "title": "Book 2",
                "author": "Author 2",
                "price": 8
            }
        ]
    }
}

# 解析JSONPath表达式
# 提取book下面的全部auther数据
jsonpath_expr = jsonpath(data, '$.store.book[*].author')
print(jsonpath_expr)
# 执行JSONPath表达式

# 输出匹配的结果
# 从复杂结构的json数据中提取数据
# 在这个示例中，我们使用`jsonpath-ng`库来解析和执行JSONPath表达式，从示例JSON数据中提取了`$.store.book[*].author`的结果。

with open('世界地区.json', mode='r', encoding='utf-8') as file:
    data = json.load(file)
# print(data)
# 提取所有的区县
json_path_ex = jsonpath(data, '$.data[0]..cchilds[*].name')
# '$.data[0]..cchilds[*].name' 表示在data的第一个列表中找当前节点下面的所有childs节点下面的的所有子节点的name属性
# print(json_path_ex)
# 提取所有的区县编码
json_path_number = jsonpath(data, '$.data[0]..cchilds[*].code')
# print(json_path_number)

# 使用json_normalize解析
df = pd.json_normalize(data['data'][0], record_path=['clist', 'pchilds', 'cchilds'],
                       meta=[['clist', 'name'], ['clist', 'pchilds', 'name']])
print(df)
