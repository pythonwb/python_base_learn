from nicegui import ui

m = ui.leaflet(center=((48.864, 2.349)))

ui.label().bind_text_from(m, 'center', lambda center: f'Center: {center[0]:.3f}, {center[1]:.3f}')

ui.label().bind_text_from(m, 'zoom', lambda zoom: f'Zoom: {zoom}')



with ui.grid(columns=2):
    ui.button('London', on_click=lambda: m.set_center((51.505, -0.090)),color='yellow')
    ui.button('Berlin', on_click=lambda: m.set_center((52.520, 13.405)),color='green')
    ui.button('New York', on_click=lambda: m.set_center((40.73,-73.935)),color='red')

    ui.button(icon='zoom_in', on_click=lambda: m.set_zoom(m.zoom + 1))
    ui.button(icon='zoom_out', on_click=lambda: m.set_zoom(m.zoom - 1))

ui.run()