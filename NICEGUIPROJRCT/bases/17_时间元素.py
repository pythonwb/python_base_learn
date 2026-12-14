from nicegui import ui

# 时间输入

time = ui.time_input('时间', value='12:30')
ui.label().bind_text_from(time, 'value', lambda v: f'时间: {v}')

# 时间选择器

ui.time(value='12:00', on_change=lambda e: result.set_text(e.value))
result = ui.label()


#
"""
带时间选择器的输入框

此演示展示了如何使用输入框实现时间选择器。我们在输入框的附加插槽中放置一个图标。当图标被点击时，我们打开一个带有时间选择器的菜单。QMenu 的 "no-parent-event" 属性用于防止点击输入框时打开菜单。由于菜单默认不带"关闭"按钮，我们为方便起见添加了一个。

时间绑定到输入框的值。因此，无论何时更改时间，输入框和时间选择器都将保持同步。
"""



with ui.input('时间') as time:
    with ui.menu().props('no-parent-event') as menu:
        with ui.time().bind_value(time):
            with ui.row().classes('justify-end'):
                ui.button('关闭', on_click=menu.close).props('flat')
    with time.add_slot('append'):
        ui.icon('access_time').on('click', menu.open).classes('cursor-pointer')


# 案例
# 结合日期选择器和时间选择器创建一个应用:当选择日期时间时在label 进行显示
ui.markdown(f"分割线{("=")*100}分割线")



def set_date_time():
    label.set_text(f"你选择的时间是:{str(date.value)} {str(time.value)}")

# 创建日期和时间选择器
with ui.date(value="2026-03-01",on_change=lambda :set_date_time()) as date:
    time = ui.time(value="13:00",on_change=lambda :set_date_time())



label=ui.label("时间日期选择:")




ui.run()