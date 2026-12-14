# 括号匹配
# 括号的使用必须遵循左右平衡原则
#
# 思路:
"""
从左到右扫描括号串，最新打开的左括号，应该匹配最先遇到的右括号
这样，第一个左括号(最早打开)，就应该匹配最后一个右括号(最后遇到)这种次序反转的识别，正好符合栈的特性!
"""


# 常规思路:提取所有的括号再进行左右比较
class Stack_check():
    def __init__(self, item: str):
        self.items = item

    # 获取字符串中所有的括号
    def check(self):
        s_lst = list(self.items)
        new_lst = [i for i in s_lst if i in ("(", ")")]
        # print(new_lst)
        # new_lst.sort() # 此处绝对不能排序,防止此类情况 ')))sss((('
        # print(new_lst)
        post = 0
        matched = True
        while post < len(new_lst) / 2 and matched:
            right_index = len(new_lst) - 1 - post
            left_object = new_lst[post]
            right_object = new_lst[right_index]
            # print(left_object,right_object)
            # print(len(new_lst) % 2)
            if left_object == "(" and right_object == ")" and len(new_lst) % 2 == 0:
                post += 1
            else:
                matched = False
            post += 1
        return matched


# 使用之前创立的栈的思路,通过栈的数据结构特性来解决
# 导入
from 栈 import Stack


def check_s(str_item):
    # 提取出所有需要用到的括号
    s_lst = list(str_item)
    new_lst = [i for i in s_lst if i in ("(", ")")]
    # 创建栈
    s = Stack()
    balanced = True
    for i in new_lst:
        if i == "(":
            # 加入栈顶
            s.push(i)
        elif s.isEmpty():
            balanced = False
        else:
            # 移出栈顶
            s.pop()
    return balanced


# 多个不同括号的匹配,({[]}),诸如此类
# 思路在于要找到括号的边界,比如{[}],就表示不匹配,遇到右括号时要判断是否与栈顶的左括号相匹配
# 定义一个函数来处理两边括号的匹配问题
def matches(open, close):
    # 定义一个字典对所有的括号做好映射
    dict_symbol = {"(": ")", "[": "]", "{": "}"}
    return dict_symbol[open] == close


# 思路2,通过索引进行判断

def matches2(open, close):
    opens = "([{"
    closers = ")]}"
    return opens.index(open) == closers.index(close)


# 编写函数检测更多括号的匹配
def parcheck_s(symnol_string):
    """
    :param str_item:要求传入的全部是括号比如"{{([][])}())}"
    :return:
    """
    # 提取出所有需要用到的括号
    # 创建栈
    s = Stack()
    balanced = True
    index = 0
    while index < len(symnol_string) and balanced:
        symbol = symnol_string[index]
        if symbol in ("(", "[", "{"):
            # 加入栈顶
            s.push(symbol)

        elif s.isEmpty():
            balanced = False
        else:
            # 判断左括号是否匹配右括号
            top = s.pop()  # 栈顶的括号
            if not matches(top, symbol):
                balanced = False
        index += 1
    return balanced


if __name__ == '__main__':
    s = Stack_check('(ss)(()))')
    s2 = Stack_check('(s(d()dd)a)')
    s3 = Stack_check(')))sss(((')
    print(s.check())
    print(s2.check())
    print(check_s('(s(d()dd)a)'))
    print(s3.check())
    print(check_s(')))sss((('))
    print(parcheck_s("{{([][])}()}"))
    print(parcheck_s("{{([][])}())}"))
    print(parcheck_s("[(])"))
    print(parcheck_s("[()}]"))