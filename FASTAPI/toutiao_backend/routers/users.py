from fastapi import APIRouter, Depends, Query,HTTPException,status
from schemas.users import UserRequest, UserInfoResponse, UserAutheResponse, UserUpdateRequest
from crud.user import user_create, user_check, create_token, authenticate_user, update_user, get_user_by_name,update_user_password
from sqlalchemy.ext.asyncio import AsyncSession
from utils.auth import get_current_user
from utils.response import success_response
from  models.users import User

from schemas.users import UserChangePasswordRequest

router = APIRouter(prefix="/api/user", tags=["User"])
from config.db_config import get_databases

# 创建路由
@router.post('/register')
async def register(user_data:UserRequest,db:AsyncSession=Depends(get_databases)):
    # 注册逻辑-> 检查用户是否存在->创建用户->生成token->响应结果
    if await user_check(db, user_data.username):
        raise HTTPException(status_code=400, detail="用户已存在")
    user = await  user_create(db,user_data)
    token=await  create_token(db,user.id)
    # return {
    #     "code": 200,
    #     "message": "注册成功",
    #     "data": {
    #         "token": token,
    #         "userInfo": {
    #             "id": user.id,
    #             "username": user.username,
    #             "bio":user.bio,
    #             "avatar": user.avatar
    #         }
    #     }
    # }
    response_data =UserAutheResponse(token=token,userInfo=UserInfoResponse.model_validate(user))
    return success_response(message="注册成功",data=response_data)


@router.post('/login')
async def login(user_data:UserRequest,db:AsyncSession=Depends(get_databases)):
    # 登录逻辑-> 检查用户是否存在->生成token->响应结果

    user = await  authenticate_user(db, user_data.username,user_data.password)


        # return {
        #       "code": 200,
        #       "message": "登录成功",
        #       "data": {
        #         "token": token,
        #         "userInfo": {
        #           "id": 1,
        #           "username": "example_user",
        #           "nickname": None,
        #           "avatar": "https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg",
        #           "bio": "这个人很懒，什么都没留下"
        #         }
        #       }
        #     }
        #

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    # 生成token
    token = await  create_token(db, user.id)

    response_data = UserAutheResponse(token=token, userInfo=UserInfoResponse.model_validate(user))

    return success_response(message="登入成功", data=response_data)




@router.get('/info')
async def get_user_info(user:User=Depends(get_current_user)):

   return success_response(message="获取用户信息成功",data=UserInfoResponse.model_validate(user))

# 修改用户信息
@router.put('/update')
async def update_user_info(user_data:UserUpdateRequest,user:User=Depends(get_current_user),db:AsyncSession=Depends(get_databases)):
    user = await update_user(db,user.username,user_data)
    return success_response(message="修改用户信息成功",data=UserInfoResponse.model_validate(user))


# 修改用户密码PUT /api/user/password
@router.put('/password')
async def update_password(password_data:UserChangePasswordRequest,
                          user:User=Depends(get_current_user),
                          db:AsyncSession=Depends(get_databases)):
    res = await update_user_password(db,user,password_data)
    if not res:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="修改密码失败,请5分钟后重试")
    return success_response(message="修改密码成功")
