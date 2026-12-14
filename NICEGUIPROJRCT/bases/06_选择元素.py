from nicegui import ui

country=['中国','美国','英国']

select_country=ui.select(country)

ui.button('选择国家',on_click=lambda:country_image.set_source(f'{select_country.value}.png')
          )

country_image= ui.image("").classes('w-64')



ui.run()