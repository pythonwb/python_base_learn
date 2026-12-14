from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.testing.config import any_async

from models.history import History
from sqlalchemy import select,func,delete

from models.news import News


from datetime import datetime
from sqlalchemy import select


async def add_news_history(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    """
    添加浏览历史
    如果存在则更新时间
    """

    # 查询是否已经浏览过
    stmt = select(History).where(
        History.user_id == user_id,
        History.news_id == news_id
    )

    result = await db.execute(stmt)

    history = result.scalar_one_or_none()


    if history:
        # 已存在，只更新时间
        history.view_time = datetime.now()

    else:
        # 不存在，新增
        history = History(
            user_id=user_id,
            news_id=news_id,
            view_time=datetime.now()
        )

        db.add(history)


    await db.commit()

    await db.refresh(history)

    return history


async def get_news_history_list(db: AsyncSession,
                      user_id: int,
                       page:int,
                       page_size:int

                      ):
    """Get history list"""

    # 获取用户历史记录总数
    count_query = select(func.count(History.id)).where(History.user_id == user_id)
    count_result = await db.execute(count_query)
    total = count_result.scalar_one()

    stmt = (select(News,
                   History.id.label('history_id'),
                   History.view_time)
            .join(History)
            .where(History.user_id == user_id)
            .order_by(History.view_time.desc())
            .limit(page_size)
            .offset((page - 1) * page_size)
            )

    result = await db.execute(stmt)
    history_list = result.all()




    return history_list,total


async def remove_news_history(db: AsyncSession, history_id: int, user_id: int):
    """Remove history from database"""
    # 先查询是否存在该记录

    query = select(History).where(History.news_id == history_id, History.user_id == user_id) # 前端称暂时存在错误暂时使用news_id == history_id
    result = await db.execute(query)
    history = result.scalar_one_or_none()

    if not history:
        return False

    # 执行删除

    # # 前端称暂时存在错误暂时使用news_id == history_id
    stmt = delete(History).where(
        History.news_id == history_id,
        History.user_id == user_id
    )

    result = await db.execute(stmt)

    print("删除影响行数：", result.rowcount)

    await db.commit()

    return True


async  def clear_news_history(db: AsyncSession, user_id: int):
    """Clear all history for a user"""
    stmt = delete(History).where(History.user_id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount