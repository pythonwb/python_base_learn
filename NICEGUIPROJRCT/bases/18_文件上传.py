from nicegui import ui

ui.upload(on_upload=lambda e: ui.notify(f'已上传 {e.name}')).classes('max-w-full')


# 上传限制
# 在此演示中，上传限制为最大文件大小 1 MB。当文件被拒绝时，会显示通知。


ui.upload(on_upload=lambda e: ui.notify(f'已上传 {e.name}'),
          on_rejected=lambda: ui.notify('文件被拒绝！,文件内容太大啦'),
          max_file_size=1_000_000).classes('max-w-full')



# 显示文件内容
from nicegui import ui, events




# 将处理函数定义为异步函数
async def handle_upload(e):
    # 使用 await 等待异步读取完成，然后再进行解码
    text = await e.file.read()
    text = text.decode('utf-8')
    # 处理文本...
    markdown.set_content(text)




ui.upload(label="上传txt文档并且显示内容",
          on_upload=handle_upload,  on_rejected=lambda: ui.notify('只接受txt文件'),
          max_file_size=1_000_000).props('accept=".txt"').classes('max-w-full') # 限制上传文件类型

markdown= ui.markdown('选择你的文件')


#
"""
上传大文件
大文件上传可能会遇到问题，因为底层 Starlette 库中设置了默认的文件大小参数。为了确保顺利上传较大的文件，建议将 Starlette 的 MultiPartParser 类中的 spool_max_size 参数从默认的 1024 * 1024（1 MB）增加到与预期文件大小一致的更高限制。

此演示将 Starlette Multiparser 保留在 RAM 中的 max_file_size 增加到 5 MB。此更改允许系统通过将文件保留在 RAM 中来更有效地处理较大的文件，从而避免将数据写入磁盘上的临时文件并防止上传"卡顿"。

但是，在允许用户上传大文件并将其保留在 RAM 中时，请注意对服务器的潜在影响。
"""


from starlette.formparsers import MultiPartParser

# 设置最大文件大小为 5 MB
MultiPartParser.spool_max_size = 1024 * 1024 * 5  # 5 MB

ui.upload(label="大文件上传,不超过5M",on_upload=lambda e: ui.notify(f'已上传 {e.name}')).classes('max-w-full')



ui.run()