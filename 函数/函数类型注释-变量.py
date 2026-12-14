# 基础数据类型注解
import json
import random

# Python中的类型注释是一种用于标注变量、函数参数和返回值等对象的类型信息的语法。
# 它可以在代码中明确指定对象的预期类型，提供静态类型检查、文档生成和代码理解等方面的好处。
# 类型注释不会影响代码的实际执行，而是为开发人员和工具提供了更多的信息和指导。
# 类型注释可以指定基本类型（如`int`、`str`、`float`等）、
# 内置类型（如`List`、`Tuple`、`Dict`等）和自定义类型（如类、类型别名等）。
# 此外，还可以使用类型标注的特殊语法，如可选类型（`Optional`）、  联合类型（`Union`）和泛型类型（`List[int]`）等。

# 类型注释可以由静态类型检查工具（如`mypy`）进行类型验证，帮助检测代码中的类型错误。

# 需要注意的是，类型注释是可选的，
# 并不强制要求在所有情况下都使用类型注释。它是一种增强代码可读性和可维护性的工具，可以根据项目需求和团队约定来选择是否使用类型注释。

# 在Python中，类型注释使用冒号（:）后跟类型表示，具体的语法规则如下：
#
# 1. **变量类型注释**: 可以直接在变量定义语句中使用类型注释，例如：
name: str = "John"
age: int = 25
salary: float = 5000.0
list_1: list['1', '2', 3]
var_1: int = 10
var_2: str = "itheima"
var_3: bool = True

# 容器类型详细注释
var_list: list[int, float, str] = [1, 3.4, '十四']
Var_dict: dict[str, int] = {'age': 88}


# 2. **函数类型注释**: 可以在函数定义语句中为参数和返回值添加类型注释，例如：
# 基本语法结构 : def func(形参名:类型,形参名:类型,形参名:类型,.....) ->类型:         # -> 指定return 的对象类型
#                pass


def add(a: int, b: int) -> int:
    return a + b


def diff(x: int, y: int) -> int:
    return x - y


# 3. **函数注解**: 除了使用类型注释外，还可以使用函数注解来指定参数和返回值的类型，
# 函数注解使用箭头（->）来表示返回值的类型，参数类型注解放在参数名后面，
# 例如：

def multiply(x: float, y: float) -> float:
    return x * y


def func(data: list):  # 对data类型进行类型注解
    data.append(data)
    pass


#

# 类对象类型注释
class Studen:
    pass


stu: Studen = Studen()  # 表示为一个类对象

# 在注释中对变量类型进行注解
var_randon = random.randint(1, 10)  # type: int
var_json = json.load('{"张三":"24"}')  # type:dict[str:int]
var_stu = Studen  # type: Studen


def function():
    return 10


var_fuction = function()  # type:int

# Union 类型,使用Union 注释联合类型 Union [类型,类型,类型,...类型]
from typing import Union

var_mylist: list[Union[str, int]] = [1, 2, 4, 'China', 'Ameraic']
mydict: dict[str, Union[str, int]] = {'name': '刘备', 'age': 77}


# 对函数进行联合注解
def func(data: Union[int, str]) -> Union[str, int]:
    pass


func()