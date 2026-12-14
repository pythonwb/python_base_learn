from fastapi import FastAPI
from fastapi.responses import HTMLResponse



# 返回html格式

app=FastAPI()

@app.get("/html",response_class=HTMLResponse)
async def read_root():
    return """
    <html>
        <head>
            <title>My HTML page</title>
        </head>
        <body>
            <h1>Hello, World!</h1>
            <p>This is an HTML page.</p>
        </body>
    </html>
    """