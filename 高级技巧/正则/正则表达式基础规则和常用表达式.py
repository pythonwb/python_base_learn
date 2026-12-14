"""
正则表达式是一种强大的文本匹配和处理工具，可以在字符串中进行模式匹配、查找、替换等操作。Python中提供了内置的`re`模块，用于处理正则表达式。

下面是一些正则表达式的基本知识和常用操作：

1. 导入re模块：
```python
import re
```

2. 字符匹配：
   - 使用普通字符匹配，例如匹配字符串中的字母、数字、符号等。
   - 使用元字符匹配特殊字符，如`.`匹配任意字符、`\d`匹配数字、`\w`匹配字母数字下划线等。

3. 字符集：
   - 使用方括号`[]`表示字符集，可以指定要匹配的字符范围，如`[abc]`匹配'a'、'b'或'c'。
   - 使用连字符`-`表示范围，如`[a-z]`匹配小写字母。
   - 使用`^`在字符集中表示取反，如`[^0-9]`匹配非数字字符。

4. 重复匹配：
   - 使用`*`表示前面的表达式可以重复零次或多次。
   - 使用`+`表示前面的表达式可以重复一次或多次。
   - 使用`?`表示前面的表达式可以重复零次或一次。
   - 使用`{n}`表示前面的表达式必须重复n次。
   - 使用`{m,n}`表示前面的表达式可以重复m次到n次。

5. 边界匹配：
   - 使用`^`表示以某个模式开始。
   - 使用`$`表示以某个模式结束。

6. 分组和捕获：
   - 使用圆括号`()`进行分组。
   - 使用`()`捕获匹配的内容，可以通过编号访问捕获的内容。

note 7. re模块的常用函数：
   - `re.match(pattern, string)`：从字符串的开头匹配模式。
   - `re.search(pattern, string)`：在字符串中搜索匹配模式的第一个位置。
   - `re.findall(pattern, string)`：返回字符串中所有匹配模式的列表。
   - `re.sub(pattern, repl, string)`：将字符串中匹配模式的部分替换为指定的字符串。
   - `re.split(pattern, string)`：根据匹配模式分割字符串。

# 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符的意思
"""
"""
当使用Python中的正则表达式时，可以使用`re`模块来进行操作。以下是Python中正则表达式的主要语法规则：

1. **普通字符：** 大多数字符只匹配它们自身。

2. **特殊字符：** 一些特殊字符具有特殊含义，如元字符。例如：
   - `.`：匹配除换行符外的任何字符。
   - `^`：匹配字符串的开头。
   - `$`：匹配字符串的结尾。
   - `*`：匹配前一个元素零次或多次。
   - `+`：匹配前一个元素一次或多次。
   - `?`：匹配前一个元素零次或一次。
   - `|`：用于在两个模式之间进行选择。
   - `()`：创建一个捕获组。
   - `[]`：定义一个字符类。
   - `{}`：指定前一个元素的重复次数。

3. **字符类：** 使用 `[]` 定义一个字符类，它匹配其中任何一个字符。
   - `[a-z]`：匹配任意小写字母。
   - `[A-Z]`：匹配任意大写字母。
   - `[0-9]`：匹配任意数字。

4. **预定义字符类：** 这些是已经定义好的一些常用字符类。
   - `\d`：匹配任意数字，等同于 `[0-9]`。
   - `\w`：匹配任意字母、数字或下划线，等同于 `[a-zA-Z0-9_]`。
   - `\s`：匹配任意空白字符，包括空格、制表符、换行符等。
   - `\D`、`\W`、`\S`：上面三个的反义，分别匹配非数字、非字母数字下划线、非空白字符。

5. **重复：** 使用 `{}` 来指定一个元素的重复次数。
   - `a{3}`：匹配 "aaa"。
   - `a{1,3}`：匹配 "a"、"aa" 或 "aaa"。

6. **捕获组：** 使用 `()` 创建捕获组，可以提取匹配的子串。
   - `(abc)`：匹配 "abc"，并将它作为一个捕获组。
   - `(a|b)`：匹配 "a" 或 "b"，并将匹配结果作为一个捕获组。

7. **转义字符：** 使用 `\` 来转义特殊字符，使其失去特殊含义。
   - `\\`：匹配 "\" 字符。
   - `\.`：匹配 "." 字符。

8. **零宽断言：** 这些用于限定匹配位置而不是实际字符。
        exp:匹配表达式
  
1.  **零宽正预测先行断言（Positive Lookahead）**：`(?=exp)`，匹配`exp`前面的位置。
2.  **零宽负预测先行断言（Negative Lookahead）**：`(?!exp)`，匹配后面不是`exp`的位置。
3.  **零宽正回顾后发断言（Positive Lookbehind）**：`(?<=exp)`，匹配`exp`后面的位置。
4.  **零宽负回顾后发断言（Negative Lookbehind）**：`(?<!exp)`，匹配前面不是`exp`的位置
   后行断言不支持匹配不定长表达式
'''


9.常用表达式
        表达式	            含义
    ^[A-Za-z]+$	            由26个字母组成的字符串
    ^[A-Za-z0-9]+$	        由26个字母和数字组成的字符串
    ^-?\d+$	                整数形式的字符串
    ^[0-9]*[1-9][0-9]*$	    正整数形式的字符串
    [1-9]\d{5}	            中国境内邮政编码
    [\u4e00-\u9fa5]	        匹配中文字符
    \d{3}-\d{8}|d{4}-\d{7}	国内固定电话号码





在Python中使用正则表达式，首先需要导入`re`模块。然后使用`re.compile()`编译正则表达式，再使用编译后的对象进行匹配。例如：

```python
import re

pattern = re.compile(r'\d+')  # 匹配连续的数字
result = pattern.findall("There are 123 apples and 456 oranges.")
print(result)  # 输出: ['123', '456']
```

这只是Python正则表达式的入门，还有更多高级用法和函数，可以根据需要深入学习。
"""
import re

# 2. 字符匹配：
#    - 使用普通字符匹配，例如匹配字符串中的字母、数字、符号等。
#    - 使用元字符匹配特殊字符，如`.`匹配任意字符、`\d`匹配数字、`\w`匹配字母数字下划线等。
# 字符串前面带上r的标记，表示字符串中转义字符无效，就是普通字符的意思


# 通过编译使用,如果需要重复使用一个正则表达式对象，则可以将正则表达式预编译成正则表达式对象，这样效率更高。
pat = re.compile(r'\d')
print(pat.findall('9527'))  # 调用编译后的的正则表达式对象中函数

# 字符匹配示例

txt = '张三平 2800李四7054 林森11200'
# 将连续数字替换为顿号
result = re.sub(r'\d+', "、", txt)
print(result)
# 在连续数字后面添加顿号
result = re.sub(r'(\d+)', r'\1、', txt)
print(result)

text = "Hello, 123 World!"
pattern = r"\d+"  # 匹配数字
result = re.findall(pattern, text)
print(result)  # 输出：['123']

text = "Hello 123 Wold Welcome Python "
result = re.findall(r"\d", text)
print(result)  # 输出:['1','2','3']
# 3. 字符集：
#  使用方括号`[]`表示字符集，可以指定要匹配的字符范围，如`[abc]`匹配'a'、'b'或'c'。
#  使用连字符`-`表示范围，如`[a-z]`匹配小写字母。
#   使用`^`在字符集中表示取反，如`[^0-9]`匹配非数字字符。

# 字符集示例
text = "abc123def456"
pattern = r"[a-z]+"  # 匹配小写字母
result = re.findall(pattern, text)
print(result)  # 输出：['abc', 'def']

text = "abcdefg232,gjk97hk"
pattern = r"[a-z]"
result = re.findall(pattern, text)
print(result)  # 输出['a', 'b', 'c', 'd', 'e', 'f', 'g', 'g', 'j', 'k', 'h', 'k']
print(re.findall(r"[a-z]+", text))  # 输出 ['abcdefg', 'gjk', 'hk']

# 重复匹配示例
text = "aaaabbbccdd"
pattern = r"a{2,3}"  # 匹配连续出现2到3个'a'
result = re.findall(pattern, text)
print(result)  # 输出：['aaa', 'aa']

text = 'aaaaccccddddefasfsdddddaljfia26562'
# 匹配连续出现三个d
print(re.findall(r"d{3}", text))  # 输出 ['ddd', 'ddd']

# 边界匹配示例
# 以某某开头
text = "hello world"
pattern = r"^hello"  # 匹配以'hello'开头的字符串
result = re.search(pattern, text)
if result:
    print("匹配成功")
else:
    print("匹配失败")
text = "hello sdsfalf  world"
# 以某某结尾
result = re.search(r"world$", text)
print(result)
if result:
    print("匹配成功")
else:
    print("匹配失败")

# 6. 分组和捕获：
#    - 使用圆括号`()`进行分组。
#    - 使用`()`捕获匹配的内容，可以通过编号访问捕获的内容。

# 分组和捕获示例
text = "Name: John, Age: 30"
pattern = r"Name: (\w+), Age: (\d+)"  # 捕获名字和年龄
result = re.search(pattern, text)
if result:
    name = result.group(1)
    age = result.group(2)
    print("Name:", name)
    print("Age:", age)
else:
    print("匹配失败")

'''
8. **零宽断言：** 这些用于限定匹配位置而不是实际字符。
        exp:匹配表达式
  
1.  **零宽正预测先行断言（Positive Lookahead）**：`(?=exp)`，匹配`exp`前面的位置。
2.  **零宽负预测先行断言（Negative Lookahead）**：`(?!exp)`，匹配后面不是`exp`的位置。
3.  **零宽正回顾后发断言（Positive Lookbehind）**：`(?<=exp)`，匹配`exp`后面的位置。
4.  **零宽负回顾后发断言（Negative Lookbehind）**：`(?<!exp)`，匹配前面不是`exp`的位置
   后行断言不支持匹配不定长表达式
'''
# 零宽断言案例演示

text = "张三100 ,李四85,王五79,麻子job,小明,kk55"

# 匹配数字前面的中文字符串
# [\u4e00-\u9fa5]	匹配中文字符串
result = re.findall(r'[\u4e00-\u9fa5]+(?=\d+)', text)  # 零宽正预测先行断言：`(?=exp)`，匹配`exp`前面的位置。
print(result)  # ['张三', '李四', '王五']

# 匹配汉字后面不是数字的中文字符串
result = re.findall(r'[\u4e00-\u9fa5]+(?!\d+)', text)  # 零宽负预测先行断言: 匹配后面不是`exp`的位置。
print(result)  # ['张', '李', '王', '麻子', '小明']

# 匹配汉字之后的数字字符串
result = re.findall(r'(?<=[\u4e00-\u9fa5])\d+', text)  # 零宽正回顾后发断言:，(?<=exp)`，匹配`exp`后面的位置。
print(result)   # ['100', '85', '79']

# # 匹配数字前面不是汉字的数字字符串
result = re.findall(r'(?<![\u4e00-\u9fa5])\d+', text)  # 零宽负回顾后发断言：`(?<!exp)`，匹配前面不是`exp`的位置
print(result)  # ['00', '5', '9', '55']

# 匹配以"author_nick_name":开头,以"aweme_id"结尾,这两者中间的字符串
text='"author_nick_name":"Best Young Lover","aweme_id":"70930033","fans_count":0,"uri":""},"video_base_info":{"account_type":0,"publish_time":1705994076,"qr_code":"https://p6.douyinpic.com/img/aweme-qrcode/BHEadc7330536843957503807~c5_720x720.webp?from=3877953530","video_id":"7327188712528284947","video_image":"https://p6-compass-sign.byteimg.com/tos-cn-p-0015/ooAHe86Wcr9rnzMP9bBB2eAhgDDQA6YgdlRugU~tplv-r3822kbksp-image.image?lk3s=e724dffa\\u0026x-expires=1706861186\\u0026x-signature=REDACTED","video_title":"也是赶上趟了吃上#孙坚 哥的摆的席了！#吃席的最高境界","video_url":"https://v3-d.douyinvod.com/2c3dc9dd8fc5d89e732a32f8ce7f7a82/65bb5f2c/video/tos/cn/tos-cn-ve-15c001-alinc2/ossAdC8rOQn5WhgAcqegbgDelvIi9a3ADMX2cB/?a=1128\\u0026ch=197\\u0026cr=3\\u0026dr=0\\u0026lr=all\\u0026cd=0%7C0%7C0%7C3\\u0026cv=1\\u0026br=1992\\u0026bt=1992\\u0026cs=0\\u0026ds=6\\u0026ft=~iiRCzzKhWH6BBU46DLo0PD1\\u0026mime_type=video_mp4\\u0026qs=0\\u0026rc=Z2hoM2lmNmQ2NGlpZmZnZUBpajpobjs6ZjhwcDMzNGkzM0BeMS81YmI2Xi0xM18yMzMuYSNecTBjcjRnYmtgLS1kLTBzcw%3D%3D\\u0026btag=10e00090000\\u0026cc=24\\u0026dy_q=1706774786\\u0026feature_id=f0150a16a324336cda5d6dd0b69ed299\\u0026l=202402011606258B40F2DCE46D1B0175F1"}},"child_rows":[{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"评论区吸顶词","word0":"孙坚搭棚子办流水席"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":21}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":1}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"评论区小蓝字","word0":"孙坚","word1":"孙坚是谁"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":4264}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":48}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"视频底部搜索","word0":"孙坚搭棚子办流水席"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":1647}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":10}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"短视频话题搜索","word0":"孙坚"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":2794}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":54}}}},{"meta":{"is_sub":"true","module":"看后主动搜","sub_module":"看后主动搜","word0":"吃上了孙坚办的流水席","word1":"孙坚"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":19725}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":144}}}}],"meta":{"author_id":"68372371931","is_ecom":"false","item_id":"7327188712528284947","publish_ts":"1705994076"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":27897}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":257}},"rank":{"value":{"unit":"number","value":1}},"search_ucnt":{"value":{"unit":"number","value":27897}},"watch_cnt":{"value":{"unit":"number","value":3504593}}}},{"base_info":{"author_base_info":{"UrlList":[],"app_id":"","author_id":"71842193050","author_logo":"https://p26.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-avt-0015_77b6f708d4b9efa2537d65c942eb723f.jpeg?from=3067671334","author_nick_name":"晋妈妈的日常","aweme_id":"lileyou520","fans_count":0,"uri":""},"video_base_info":{"account_type":0,"publish_time":1706520666,"qr_code":"https://p3.douyinpic.com/img/aweme-qrcode/muIytJ7330526305735198501~c5_720x720.webp?from=3877953530","video_id":"7329406877211610383","video_image":"https://p6-compass-sign.byteimg.com/tos-cn-p-0015/o0BZDAA8MQ0fe9EgZvAtqZQ0xASunbSBCQllW3~tplv-r3822kbksp-image.image?lk3s=e724dffa\\u0026x-expires=1706861123\\u0026x-signature=REDACTED","video_title":"一切准备完毕 美美的迎接新年 #兰时光精华","video_url":"https://v5.douyinvod.com/60bde09534863cfe392f6b9bb545a704/65bb5f53/video/tos/cn/tos-cn-ve-15c001-alinc2/owtAABD0aXnz9cgqZZqM8p3AbfCgelIAcBQuWy/?a=1128\\u0026ch=197\\u0026cr=3\\u0026dr=0\\u0026lr=all\\u0026cd=0%7C0%7C0%7C3\\u0026cv=1\\u0026br=1643\\u0026bt=1643\\u0026cs=0\\u0026ds=6\\u0026ft=~iiRCzzKhWH6BeF46DLo0PD1\\u0026mime_type=video_mp4\\u0026qs=0\\u0026rc=ZjVkaWg2MzpmPGk5OzQ3O0BpM281ZGk6ZnVucDMzNGkzM0BjNDEtXy5fXy8xX2EyNjVjYSMtYGxqcjRnYG9gLS1kLS9zcw%3D%3D\\u0026btag=10e000ad200\\u0026cdn_n80=1\\u0026dy_q=1706774723\\u0026feature_id=f0150a16a324336cda5d6dd0b69ed299\\u0026l=20240201160522E316B746EE613B01729F"}},"child_rows":[{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"评论区吸顶词","word0":"兰时光精华"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":5441}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":6}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"评论区小蓝字","word0":"兰时光精华"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":297}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":0}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"视频底部搜索","word0":"兰时光精华"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":21471}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":5}}}},{"meta":{"is_sub":"true","module":"看后推荐搜","sub_module":"短视频话题搜索","word0":"兰时光精华"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":121}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":0}}}},{"meta":{"is_sub":"true","module":"看后主动搜","sub_module":"看后主动搜","word0":"兰时光精华","word1":"兰时光精华100ml"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":543}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":3}}}}],"meta":{"author_id":"71842193050","is_ecom":"false","item_id":"7329406877211610383","publish_ts":"1706510600"},"metrics":{"content_show_ucnt":{"value":{"unit":"number","value":27593}},"pay_amt":{"value":{"unit":"price","value":0}},"pay_ucnt":{"value":{"unit":"number","value":0}},"product_show_ucnt":{"value":{"unit":"number","value":14}},"rank":{"value":{"unit":"number","value":2}},"search_ucnt":{"value":{"unit":"number","value":27597}},"watch_cnt":{"value":{"unit":"number","value":18108231}}}},{"base_info":{"author_base_info":{"UrlList":[],"app_id":"","author_id":"3667583439744557","author_logo":"https://p11.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-i-0813_43ce4c6a1f72471e8eaea98f6dd30b88.jpeg?from=3067671334","author_nick_name":"沛瑶小姨","aweme_id":'
result=re.findall(r'(?<="author_nick_name":).*?(?="aweme_id")',text)
print(result)