from fastapi import HTTPException,Header,Depends
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_databases
from crud.user import get_user_by_token


# 根据token 查询用户返回用户信息
async def get_current_user(authorization:str=Header(...,alias="Authorization"),
                           db:AsyncSession=Depends(get_databases)):
    """
    这行代码使用了FastAPI的依赖注入系统来获取HTTP请求头中的Authorization字段：
    Header(...)：表示从请求头中获取值
    alias="Authorization"：指定请求头的字段名为"Authorization"
    str：声明参数类型为字符串
    ...：表示该参数是必需的，如果请求头中没有Authorization字段会自动返回422错误
    2. token = authorization.split(" ")[1] 的作用
    这行代码解析标准的Bearer Token格式：

    Authorization请求头的标准格式是：Bearer <token_value>
    split(" ")：按空格分割字符串
    [1]：获取分割后的第二部分（索引为1），即实际的token值
    例如：

    Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
    执行后得到：

    token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

    """

    #token = authorization.split(" ")[1]
    token=authorization.replace("Bearer ","")

    user = await get_user_by_token(db,token)
    if not user:
        raise HTTPException(status_code=401,detail="无效令牌或者已经过期")
    return user