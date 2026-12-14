from fastapi import FastAPI
from routers import news,users,favorite,history
from fastapi.middleware.cors import CORSMiddleware

from utils.excepetion_handler import register_exception_handlers

app = FastAPI()
# 注册全局异常处理器
register_exception_handlers( app)
app.add_middleware(CORSMiddleware,
                   allow_origins=["*"],     # 允许所有来源
                   allow_credentials=True,  # 允许携带cookie
                   allow_methods=["*"],      # 允许所有请求方法
                   allow_headers=["*"])     # 允许所有头部

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}



# 挂载路由
app.include_router(news.router)

app.include_router(users.router)

app.include_router(favorite.router)

app.include_router(history.router)






if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)

