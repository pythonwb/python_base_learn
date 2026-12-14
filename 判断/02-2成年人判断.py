# 判断是否成年
age = int(input('请输入你的年龄'))
if age <=18:
    print('对不起你的年龄为:%s,未成年请离开网吧' % age)
else:
    print(f"您的年龄为{age},满足要求请进")