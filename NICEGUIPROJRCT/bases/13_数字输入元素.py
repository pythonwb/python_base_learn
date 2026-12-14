from nicegui import ui



ui.number(label='Number', value=3.1415927, format='%.2f',
          on_change=lambda e: result.set_text(f'您输入了: {e.value}'))
result = ui.label()


# 可清除
i = ui.number(value=42).props('clearable')
ui.label().bind_text_from(i, 'value')

# 写一个应用---计算器的加减乘除

first_number=ui.number(label='第一个数字', placeholder='请输入数字')

second_number=ui.number(label='第二个数字', placeholder='请输入数字')



# 计算规则按钮
# 加法
add_button = ui.button('+', on_click=lambda: calculate('+'))
# 减法
sub_button = ui.button('-', on_click=lambda: calculate('-'))
# 乘法
mul_button = ui.button('*', on_click=lambda: calculate('*'))
# 除法
div_button = ui.button('/', on_click=lambda: calculate('/'))


cal_result= ui.label()
# 定义函数完成计算
def calculate(op):
    try:
        num1 = float(first_number.value)
        num2 = float(second_number.value)

        if op == '+':
            cal_result.set_text(f'结果: {num1 + num2}')
        elif op == '-':
            cal_result.set_text(f'结果: {num1 - num2}')
        elif op == '*':
            cal_result.set_text(f'结果: {num1 * num2}')
        elif op == '/':
            if num2 == 0:
                cal_result.set_text('错误: 除数不能为零')
            else:
                cal_result.set_text(f'结果: {num1 / num2}')
    except ValueError:
        cal_result.set_text('错误: 请输入有效的数字')





ui.run()