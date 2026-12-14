from nicegui import ui

ui.label('分割线之上')
ui.separator()
ui.label('分割线之下')




with ui.splitter() as splitter:
    with splitter.before:
        ui.label('This is some content on the left hand side.').classes('mr-2')
    with splitter.after:
        ui.label('This is some content on the right hand side.').classes('ml-2')


with ui.splitter().classes('w-64') as splitter:
    with splitter.before:
        ui.image('中国.png').classes('w-32')
        ui.label('中国国旗')

    with splitter.after:
        ui.image('美国.png').classes('w-32')
        ui.label('美国国旗')

ui.run()