from nicegui import ui





# 输入文本调用元素
# 当用户输入不同的文件名展示不同的图片
file_input=ui.input(label='文件名', placeholder='输入文件名')

button= ui.button('加载图片', on_click=lambda: set_image(str(file_input.value)))

image= ui.image("").classes('w-64')


def set_image(filename):
    image.set_source(f"{filename}") # 重新定位source


ui.run()