from nicegui import ui


data={'number1':11,'number2':22}

text= ui.label().bind_text_from(data,'number1',backward=lambda a:f'The first number is {a}')

text2= ui.label().bind_text_from(data,'number2',backward=lambda a:f'The second number is {a}')

# 选择器
select= ui.select(['The first number','The second number'])

with ui.row():

    up_button=ui.button('UP',on_click=lambda: add(),color='green')
    down_buton = ui.button('DOWN',on_click=lambda: sub(),color='red')

def add():
    if select.value== 'The first number' :
        data['number1']+=1
    if select.value== 'The second number':
        data['number2']+=1

def sub():
    if select.value== 'The first number' :
        data['number1']-=1
    if select.value== 'The second number':
        data['number2']-=1


ui.run()