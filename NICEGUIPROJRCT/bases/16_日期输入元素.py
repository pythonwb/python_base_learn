from nicegui import ui

date = ui.date_input('日期', value='2025-05-31')
ui.label().bind_text_from(date, 'value', lambda v: f'日期: {v}')


#日期输入

"""
日期范围输入
此演示展示了如何使用日期输入框进行范围选择。

由于输入框期望字符串类型的值，因此值被格式化为 '起始日期 - 结束日期' 的字符串。
"""

from nicegui import ui

date = ui.date_input('范围', value='2025-05-01 - 2025-05-31', range_input=True)
date.classes('w-60')
ui.label().bind_text_from(date, 'value', lambda v: f'范围: {v}')


"""
带日期过滤的日期输入
此演示展示了如何通过自定义 .picker（底层的 ui.date 元素）来为日期输入框添加日期过滤。
"""


date = ui.date_input('日期', value='2025-11-15')
date.picker.props[':options'] = 'date => date >= "2025/11/10"'
ui.label().bind_text_from(date, 'value', lambda v: f'日期: {v}')
# 日期选择器


ui.date(value='2023-01-01', on_change=lambda e: result.set_text(e.value))
result = ui.label()
"""

带日期选择器的输入框
此演示展示了如何使用输入框实现日期选择器。我们在输入框的附加插槽中放置一个图标。当图标被点击时，我们打开一个带有日期选择器的菜单。QMenu 的 "no-parent-event" 属性用于防止点击输入框时打开菜单。由于菜单默认不带"关闭"按钮，我们为方便起见添加了一个。

日期绑定到输入框的值。因此，无论何时更改日期，输入框和日期选择器都将保持同步。
"""


with ui.input('日期') as date:
    with ui.menu().props('no-parent-event') as menu:
        with ui.date().bind_value(date):
            with ui.row().classes('justify-end'):
                ui.button('关闭', on_click=menu.close).props('flat')
    with date.add_slot('append'):
        ui.icon('edit_calendar').on('click', menu.open).classes('cursor-pointer')



"""
日期范围输入
您可以使用 "range" 属性选择日期范围。value 将是一个包含 "from" 和 "to" 键的字典。
以下演示展示了如何将日期范围选择器绑定到输入框，使用 forward 和 backward 函数在日期选择器的字典和输入字符串之间进行转换。

"""


date_input = ui.input('日期范围').classes('w-40')
ui.date().props('range').bind_value(
    date_input,
    forward=lambda x: f'{x["from"]} - {x["to"]}' if x else None,
    backward=lambda x: {
        'from': x.split(' - ')[0],
        'to': x.split(' - ')[1],
    } if ' - ' in (x or '') else None,
)

# 日期过滤

ui.date().props('''default-year-month=2023/01 :options="date => date <= '2023/01/15'"''')


ui.run()