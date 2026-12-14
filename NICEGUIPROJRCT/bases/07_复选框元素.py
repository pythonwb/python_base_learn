from nicegui import ui


butoon = ui.button('保存',on_click=lambda :set())


def set():
    x=0
    if cb_TM.value == True and cd_TB.value == True:
        # 如果
        label.set_text("不能够同时选择多个")
        x=1
    if cb_TM.value == False and cd_TB.value == False:
        label.set_text("请至少选择一个")
        x=1

    if cb_TM.value == True and x == 0:
        label.set_text("你选择了天猫")
        image_shop_type.set_source('天猫.png')

    if cd_TB.value == True and x == 0:
        label.set_text("你选择了淘宝")
        image_shop_type.set_source('淘宝.png')




# 选择shop类型
cb_TM =ui.checkbox('天猫',on_change=lambda :label.set_text('天猫'))
cd_TB=ui.checkbox('淘宝',on_change=lambda :label.set_text('淘宝'))

image_shop_type=ui.image("").classes('w-32')

label= ui.label('选择你喜欢的购物平台')
ui.run()