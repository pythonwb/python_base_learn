from nicegui import ui

with ui.row():
    with ui.expansion('Expand me', icon='work').classes('w-96'):
        with ui.scroll_area().classes('w-32 h-32 border'):
            ui.label('I scroll. ' * 20)
    with ui.column().classes('p-4 w-32 h-32 border'):
        ui.label('I will not scroll. ' * 10)

ui.run()