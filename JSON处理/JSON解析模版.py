import pandas as pd


# isinstance 是 Python 中的一个内置函数，用于检查一个对象是否是指定类型或类型元组中的一种类型。其语法如下：
# isinstance(object, classinfo)
# x = 5
# print(isinstance(x, int))  # True，因为 x 是 int 类型的实例
# print(isinstance(x, str))  # False，因为 x 不是 str 类型的实例
#
# y = "Hello"
# print(isinstance(y, (str, list, dict)))  # True，因为 y 是 str 类型的实例


def parse_json(data):
    tmp_dict={}
    if isinstance(data, dict):
        # 循环遍历字典
        for key, value in data.items():
            print(f"Key: {key}")
            tmp_dict[key]=value
            if isinstance(value, (dict, list)):
                parse_json(value)  # 递归调用自身处理嵌套的字典或列表
            else:
                print(f"Value: {value}")
    elif isinstance(data, list):
        for item in data:
            parse_json(item)  # 递归调用自身处理嵌套的字典或列表

    else:
        print(f"Value: {data}")
    return None

# 示例JSON数据
json_data = {
    "name": "Alice",
    "age": 30,
    "address": {
        "city": "New York",
        "postal_code": "10001"
    },
    "hobbies": ["reading", "hiking"]
}

# 调用递归函数解析JSON数据
print(parse_json(json_data))


