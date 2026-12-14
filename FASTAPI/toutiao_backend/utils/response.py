from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder



def success_response(message:str="success",data=None):
    # 先定义响应的格式
    content = {'code':200,
               'message':message,
               'data':data}
    # 目标:把任何的pydantic fastapi orm 对象都要正常响应为上面的格式
    return JSONResponse(content=jsonable_encoder(content))