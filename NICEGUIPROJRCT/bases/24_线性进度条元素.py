from nicegui import ui


# 基础演示
slider = ui.slider(min=0, max=1, step=0.01, value=0.0)
# 显示进度
ui.linear_progress().bind_value_from(slider, 'value')





#  填写信息的同时展示填写进度


Name= ui.input('Name',on_change=lambda :update_slider())

Surname= ui.input('Surname',on_change=lambda :update_slider())

gender = ui.radio(['Male', 'Female'], on_change=lambda :update_slider())

country=ui.select( options=['England','USA','China'],label='Gender',on_change=lambda :update_slider())

ui.button('保存', icon='Save',color='green', on_click=lambda :save())


slider = ui.slider(min=0, max=1, step=0.25, value=0.0)

ui.linear_progress().bind_value_from(slider, 'value')


# 更新进度条
def update_slider():
    if Name.value!="" and slider.value<0.25:
        slider.value+=0.25
    if Surname.value!="" and slider.value<=0.25:
        slider.value+=0.25
    if gender.value is not None and slider.value<=0.5:
        slider.value+=0.25
    if country.value is not None and slider.value<=0.75:
        slider.value+=0.25

def save():
    ui.label(f"姓名:{Surname.value}{Name.value} ,性别:{gender.value},国籍: {country.value}")
    ui.notify('保存成功')


ui.run()