from nicegui import ui

name = ui.input("Name")
file_name =ui.input("File_Name")


save_button = ui.button("Save",icon='Save',color='green',on_click=lambda:save())
def save():
    with ui.expansion(name.value,icon='work').classes('w-96'):
        
        ui.image(f'{file_name.value}.png').classes('w-96')

ui.run()