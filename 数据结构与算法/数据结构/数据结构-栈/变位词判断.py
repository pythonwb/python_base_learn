# 输入两个字符串单词,判断两个单词是否为变位词(字母相同,位置不同)
# 例如:heart 和 earth ,python和typhon 就是两组变位词


# 解法一:对两个字符串进行逐个单词的比较

def check_words(s1, s2: str):
    # 先比较字符串长度,长度不同肯定不相同
    if len(s1) == len(s2):
        # 将两个字符串都分解为变量(python中字符串是不可变的数据类型)
        s1_lst = list(s1)
        s2_lst = list(s2)
        for i in s1_lst:
            # 如果字母在第二个中就删除
            if i in s2_lst:
                s2_lst.remove(i)
        if len(s2_lst) == 0:
            return True
        else:
            return False
    else:
        return False


# 解法2 先排序再比较

def check_words2(s1: str, s2: str):
    if len(s1) == len(s2):
        # 将两个字符串都分解为变量(python中字符串是不可变的数据类型)
        s1_lst = list(s1)
        s2_lst = list(s2)
        # 排序
        s1_lst.sort()
        s2_lst.sort()
        post = 0
        match = True
        while post < len(s1) and match:
            if s1_lst[post] == s2_lst[post]:
                post += 1
            else:
                match = False
            return match
    else:
        return False


# 解法3 暴力解题法: 对s1中的字母进行全排列再和s2进行比较

# 解法4 计数比较法:对于每个字母出现的次数进行统计然后进行比较,每个字母的次数都相同那就是变位词

if __name__ == '__main__':
    print(check_words('python', 'typhon'))
    print(check_words('abcd', 'dcba'))
    print(check_words('abcad', 'dcaba'))
    print(check_words2('abcad', 'dcaba'))
