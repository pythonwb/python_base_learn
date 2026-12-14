from nicegui import ui


# 颜色输入

label = ui.markdown('**选一个颜色吧**').classes('text-3xl')

ui.color_input(label='Color', value='#000000',
               on_change=lambda e: label.style(f'color:{e.value}'))


# 颜色选择器
with ui.button(icon='colorize') as button:
    ui.color_picker(on_pick=lambda e: button.style(f'background-color:{e.color}!important'))# 颜色选择器




button2 = ui.button(icon='colorize',on_click=lambda :select_color())

def select_color():
    ui.color_picker(on_pick=lambda e:button2.style(f'background-color:{e.color}!important'))



# 自定义颜色选择

with ui.button(icon='palette'):
    picker = ui.color_picker(on_pick=lambda e: ui.notify(f'您选择了 {e.color}'))
    picker.q_color.props('default-view=palette no-header no-footer')



ui.run()