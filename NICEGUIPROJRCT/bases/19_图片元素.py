from nicegui import ui

#  普通图片带跳转

# 按照行分组
with ui.row(): # 显示在同一行
    with ui.link(target="https://www.taobao.com/"):
        with ui.image(source="淘宝.png").classes("w-48"):
            ui.label("淘宝").classes('absolute-bottom text-subtitle-2 text-center')


    with ui.link(target="https://www.tmall.com/"):
        with ui.image(source="天猫.png").classes("w-48"):
            ui.label("天猫").classes('absolute-bottom text-subtitle-2 text-center')


# 字幕和叠加 Captions and Overlays

with ui.image('https://picsum.photos/id/29/640/360'):
    ui.label('Nice!').classes('absolute-bottom text-subtitle2 text-center')

with ui.image('https://cdn.stocksnap.io/img-thumbs/960w/airplane-sky_DYPWDEEILG.jpg'):
    ui.html('''
        <svg viewBox="0 0 960 638" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
        <circle cx="445" cy="300" r="100" fill="none" stroke="red" stroke-width="10" />
        </svg>
    ''').classes('w-full bg-transparent')


# 视差图片 Parallax Image

with ui.scroll_area():
    ui.label('上方的一些文本...').classes('border h-32 w-full')
    with ui.parallax('https://cdn.quasar.dev/img/parallax2.jpg', height=200):
        ui.label('文本').classes('text-white')
    ui.label('下方的一些文本...').classes('border h-32 w-full')


ui.run()