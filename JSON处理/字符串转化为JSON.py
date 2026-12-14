import json
import pandas as pd

with open('看后搜.txt',mode="r", encoding='utf-8') as f:
    s=f.readline()
    print(type(s))

    #print(s)
    print("*"*55)
    # # 将原始字符串转换为JSON对象
    for s in s.split('}{'):
        print(s)
    #
    # # 提取author_nick_name字段
    # author_names = [obj['author_nick_name'] for obj in json_objects]


# `json.load` 和 `json.loads` 都是 Python 中用于处理 JSON 数据的函数，它们之间的区别在于：
#
# 1. `json.load` 用于从文件中读取 JSON 数据，将 JSON 数据解析为 Python 对象。
# 2. `json.loads` 用于将 JSON 格式的字符串解析为 Python 对象。
#
# 具体来说：
# - `json.load` 接受一个文件对象作为参数，从文件中读取 JSON 数据并将其解析为 Python 对象。
# - `json.loads` 接受一个 JSON 格式的字符串作为参数，将其解析为 Python 对象。
#
# 下面是使用示例：
#
# ```python
import json

# 使用 json.load 从文件中读取 JSON 数据
with open('data.json', 'r') as file:
    data = json.load(file)
    print(data)

# 使用 json.loads 将 JSON 格式的字符串解析为 Python 对象
json_string = '{"name": "Alice", "age": 30}'
data = json.loads(json_string)
print(data)
# ```
#
# 在这个示例中，`json.load` 从文件中读取 JSON 数据并将其解析为 Python 对象，而 `json.loads` 将 JSON 格式的字符串解析为 Python 对象。
#
# 希望这样能够帮助你理解它们之间的区别。如果你有任何其他问题，请随时告诉我。


