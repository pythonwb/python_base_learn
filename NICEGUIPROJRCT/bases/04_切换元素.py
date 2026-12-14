from nicegui import ui

label  = ui.label("这是一个标签")



toggle_text = ui.toggle(['文本1','文本2'],
                        value='文本2' ,# 默认值,
                        on_change= lambda :label.set_text(f'你点击了{toggle_text.value}')

                        )
# 添加图片
image1 = ui.image('淘宝.png').classes('w-32') # 本地图片

image = ui.image('天猫.png').classes('w-32') # 本地图片

# 也可以同时添加多张图片进行切换

toggle_image = ui.toggle(['淘宝','天猫'],on_change=lambda:image.set_source(f"{toggle_image.value}.png"))
ui.run()