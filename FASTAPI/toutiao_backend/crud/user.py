import uuid
from datetime import datetime, timedelta

from fastapi import HTTPException
from sqlalchemy import select,update
from sqlalchemy.ext.asyncio import AsyncSession

from models.users import User, UserToken
from schemas.users import UserRequest, UserUpdateRequest,UserChangePasswordRequest
from utils.scurity import hash_password, verify_password



async def user_check(db: AsyncSession, user_name: str):
    stmt = select(User).where(User.username == user_name)
    result = await db.execute(stmt)
    return result.scalars().one_or_none()


async def get_user_by_name(db: AsyncSession, username: str):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalars().one_or_none()


async def user_create(db: AsyncSession, user_data: UserRequest):
    user_dict = user_data.model_dump()
    user_dict["password"] = hash_password(user_dict["password"])

    user = User(**user_dict)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def create_token(db: AsyncSession, user_id: int):
    token = str(uuid.uuid4())
    expires_time = datetime.now() + timedelta(days=7)

    stmt = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(stmt)
    user_token = result.scalars().one_or_none()

    if user_token:
        user_token.token = token
        user_token.expires_at = expires_time
    else:
        user_token = UserToken(user_id=user_id, token=token, expires_at=expires_time)
        db.add(user_token)

    await db.commit()
    return token


async def authenticate_user(db: AsyncSession, username: str, password: str):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    user = result.scalars().one_or_none()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    if not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid password")

    return user


async def get_user_by_token(db: AsyncSession, token: str):
    stmt = select(UserToken).where(UserToken.token == token)
    result = await db.execute(stmt)
    db_token = result.scalars().one_or_none()

    if not db_token or db_token.expires_at < datetime.now():
        return None

    query = select(User).where(User.id == db_token.user_id)
    result = await db.execute(query)
    return result.scalars().one_or_none()


# 更新用户信息
#user_data 是一个Pydantic类型，得到字典 >** 解包
async def update_user(db: AsyncSession, username: str, user_data: UserUpdateRequest):
    # update(User).where(User.username == username).values(字段=值, 字段=值)
    # user_data 是一个Pydantic类型，得到字典 >** 解包
    # 没有设置值的不更新
    query = update(User).where(User.username == username).values(**user_data.model_dump(exclude_unset=True, exclude_none=True))
    result = await db.execute(query)
    await db.commit()
    # 检查更新
    if result.rowcount== 0:
        raise HTTPException(status_code=404,detail="用户不存在")
    #获取一下更新后的用户
    updated_user = await get_user_by_name(db, username)
    return updated_user


#修改用户密码 验证旧密码-新密码转密文-更新
async def update_user_password(db: AsyncSession, user: User, password_data: UserChangePasswordRequest):
    # 验证旧密码
    if not verify_password(password_data.old_password, user.password):
        raise HTTPException(status_code=401, detail="密码错误")

    # 新密码加密
    new_password_hash = hash_password(password_data.new_password)

    user.password= new_password_hash

    db.add(user) # 增加这一句的作用在于由SQLAlchemy真正接管这个 User 对象,可以确保100%更新
    await db.commit()
    return True

