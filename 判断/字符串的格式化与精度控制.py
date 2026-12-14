class_number = 58
avg_salary = '15k'
messages = 'python大数据科班第 %s 期,毕业薪酬为：%s' % (class_number, avg_salary)
print(messages)
price = 5.5
name = '板桥菜市场'
date = '2023'
f_cats = '苹果'
kg = 9
messages2= '%s 年，在%s买%s的价格是%.1f/斤，我一共买了%d斤' %(date, name, f_cats, price,kg)
print(messages2)
num = 3
num2 =3.14
num3= 3.1415926
print('数字1是%d,数字2是%.1f,数字3是%.3f' %(num,num2,num3))
print('数字3，限制宽度为5：%5d'%num)
print('数字3.1415926，限制宽度为9，精度为5：%9.5f' % num3) # 宽度为字符串数字的总长度不包括小数点，精度为保留的小数点位数，结果为四舍五入
print('数字3.1415926，默认宽度，精度为3：%.3f' % num3)


# 快速格式化的方法：f"{占位}“
name = '贵州茅台'
set_up_year = 1990
stock_price = 55.68
# f :format
print(f"中国股票市场的{name}有着悠久的历史，成立于{set_up_year}，如今的股价为：{stock_price}每股")

# 字符串—————表达式的格式化
print(f'2*3={2*3}')
print("字符串在python的类型是：%s" % type('字符串'))
print(f'字符串在python的类型是：{type("字符串")}')

#练习：
name ='传智播客'
stock_price = 19.99
stock_code = '003234'
grow_factor = 1.2
growth_day = 7
print(f'公司：{name},股票代码：{stock_code},当前股价：{stock_price}')  # 本行使用f'{}'输出
print('每日增长系数为：%.2f,经过%d天的增长之后，股价达到了%.2f' % (grow_factor,growth_day,stock_price*(grow_factor**growth_day)))  # 本行使用%占位符输出
print(f'公司：{name},股票代码：{stock_code},当前股价：{stock_price:.2f},增长:{grow_factor:.3f}')  # 控制精度输出
# 输入语句
print('请输入你的名字')
name = input()
print('Get!,%s很高兴认识你' % name)