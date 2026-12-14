# `json_normalize`是pandas库中的一个函数，用于将嵌套的JSON数据转换为扁平化的DataFrame。这个函数非常有用，因为在处理嵌套的JSON数据时，我们通常希望将其转换为DataFrame以便进行分析和处理。
#
# 下面是`json_normalize`函数的基本用法和参数讲解：
#
# ```python
import pandas as pd
# pd.json_normalize(data, record_path=None, meta=None, sep='.', max_level=None)

# - `data`: 要转换的JSON数据，可以是字典、列表或JSON字符串。
# - `record_path`: 用于指定要展开的嵌套记录的路径。如果不指定，则默认展开整个JSON数据。
# - `meta`: 用于指定要保留的元数据列，可以是字符串、列表或字典。
# - `sep`: 用于指定生成列名的分隔符，默认为`.`。
# - `max_level`: 用于指定展开的最大层级，超过这个层级的嵌套将被忽略。

from pandas import json_normalize

# 示例JSON数据
data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001"
    },
    "hobbies": ["reading", "hiking"]
}

# 使用json_normalize函数将JSON数据转换为DataFrame
df = json_normalize(data, sep='_')
print(df)
print('*'*100)
# 在这个示例中，我们使用`json_normalize`函数将嵌套的JSON数据`data`转换为DataFrame。
# 我们指定了`sep='_'`参数，这样生成的列名中的嵌套层级分隔符将会是下划线。最终生成的DataFrame将会是扁平化的，方便进行进一步的数据分析和处理。

# 当使用`json_normalize`函数时，可以使用以下参数来实现不同的功能：


data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001"
    },
    "hobbies": ["reading", "hiking"]
}

# 指定展开的路径为'hobbies'
df = json_normalize(data, record_path='hobbies')
# df2=json_normalize(data,record_path=['name','age','hobbies']) # 错误用法 只能接收字符参数
print(df)
print('*'*100)
# 3. `meta`: 用于指定要保留的元数据列，可以是字符串、列表或字典。

data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001"
    },
    "hobbies": ["reading", "hiking"]
}

# 指定保留'name'和'age'作为元数据列
df = json_normalize(data, meta=['name', 'age'])
print(df)
print('*'*100)
# 4. `sep`: 用于指定生成列名的分隔符，默认为`.`。


data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001"
    },
    "hobbies": ["reading", "hiking"]
}

# 指定分隔符为'_'
df = json_normalize(data, sep='_')
print(df)
print('*'*100)
# 5. `max_level`: 用于指定展开的最大层级，超过这个层级的嵌套将被忽略。


data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001",
        "details": {
            "street": "123 Main St",
            "apt": "Apt 101"
        }
    }
}
print('*'*100)
# 指定最大展开层级为1
df = json_normalize(data, max_level=1)
print(df)

