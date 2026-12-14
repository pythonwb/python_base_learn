from models.news import News
from models.users import User
from models.favorite import Favorite
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,func,delete

async  def is_favorite(user_id:int,news_id:int,db:AsyncSession):
    """
    :param user_id:
    :param news_id:
    :param db:
    :return:
    """
    query= select(Favorite).where(Favorite.user_id==user_id,Favorite.news_id==news_id)
    result = await db.execute(query)
    if result.scalar_one_or_none():
        return True
    return False



async def add_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id:int
):

    favorite = Favorite(user_id=user_id, news_id=news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite

async def remove_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id:int
):
    # 先检查是否收藏
    query = select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    favorite = result.scalar_one_or_none()
    if favorite:
        await db.delete(favorite) # 删除收藏
        await db.commit()
    return favorite

async def get_user_favorites(
        db: AsyncSession,
        user_id: int,
        page: int,
        page_size: int):

    # 获取用户收藏总数
    count_query = select(func.count(Favorite.id)).where(Favorite.user_id ==user_id)
    count_result = await db.execute(count_query)
    total = count_result.scalar_one()

    # 重名字段起别名
    query = (
        select( News,Favorite.created_at.label('favorite_time'),Favorite.id.label('favorite_id'))
        .join(Favorite, Favorite.news_id == News.id)
        .where(Favorite.user_id == user_id)
        .order_by(Favorite.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    result = await db.execute(query)
    rows= result.all()
    return rows,total


async def clean_user_favorites(db: AsyncSession, user_id: int):

    # 统计总数
    stmt = delete(Favorite).where(Favorite.user_id == user_id)
    result = await db.execute(stmt)

    await db.commit()

    return result.rowcount or 0
