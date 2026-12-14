from nicegui import ui
 #添加图片


SHOP_Image = ui.image('').classes('w-32') # 本地图片

TM_Image = ui.image('').classes('w-32') # 本地图片

# 切换
toggle_image= ui.toggle(['淘宝','天猫'],
                        on_change=lambda :SHOP_Image.set_source(f"{toggle_image.value}.png")
                        )

# 单选
radio_image= ui.radio(['中国','美国'],on_change=lambda :TM_Image.set_source(f"{radio_image.value}.png"))


ui.run()