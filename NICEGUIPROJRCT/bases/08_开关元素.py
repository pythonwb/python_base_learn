from nicegui import ui


switch_china = ui.switch('中国 ️', value=False,on_change=lambda :set_on())


switch_usa = ui.switch('美国', value=False, on_change=lambda :set_on())


def set_on():

    if switch_china.value==True and switch_usa.value==False:
        # 展示国旗
        label.set_visibility(True)
        country.set_source("中国.png")
        label.set_text('你选择了中国')
        country.set_visibility(True)


    if switch_china.value==False and switch_usa.value==True:
        label.set_visibility(True)
        country.set_source("美国.png")
        label.set_text('你选择了美国')
        country.set_visibility(True)

    if switch_china.value == True and switch_usa.value == True:
        #label.set_visibility(False) # 阻止标签对象的显示
        country.set_visibility(False)
        label.set_text('你只能选择一个')

    if switch_china.value == False and switch_usa.value == False:
        label.set_visibility(False)
        country.set_visibility(False)






country =ui.image("").classes('w-32')

label=ui.label()

ui.run()

