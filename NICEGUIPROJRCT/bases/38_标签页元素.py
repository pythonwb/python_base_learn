from nicegui import ui

with ui.tabs().classes('w-full') as tabs:
    login = ui.tab('登入')
    sigup= ui.tab('注册')

with ui.tab_panels(tabs, value=login).classes('w-full'):
    with ui.tab_panel(login):
        user_name=ui.input(placeholder='用户名')
        password=ui.input(placeholder='密码')
        ui.button('登入', icon='login',on_click=lambda: ui.notify('登入成功'),color='green')
    with ui.tab_panel(sigup):
        user_name= ui.input(placeholder='用户名')
        password= ui.input(placeholder='密码')
        ui.button('注册', on_click=lambda: ui.notify('注册成功'))





with ui.tabs().classes('w-full') as tabs:
    one = ui.tab('One')
    two = ui.tab('Two')
with ui.tab_panels(tabs, value=two).classes('w-full'):
    with ui.tab_panel(one):
        ui.label('First tab')
    with ui.tab_panel(two):
        ui.label('Second tab')

ui.run()