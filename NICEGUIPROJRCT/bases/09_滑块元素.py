from nicegui import ui


label=ui.label("value:0")

def refresh():
    label.set_text(f"value:{slider.value}")

    if slider.value==0:
        image.set_visibility(False)
    if slider.value==1:
        image.set_visibility(True)
        image.set_source('中国.png')
    if slider.value==2:
        image.set_source('人像.jpeg')
    if slider.value==3:
        image.set_source('天猫.png')
    if slider.value==4:
        image.set_visibility(False)
        slider.set_enabled(False)




slider= ui.slider(min=0, max=4, on_change=lambda :refresh()).props('label-always')

image=ui.image('').classes('w-64')








ui.run()