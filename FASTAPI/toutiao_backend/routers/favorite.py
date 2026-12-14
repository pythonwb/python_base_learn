from fastapi import APIRouter,Depends,Query,HTTPException,status

from models.users import User
from schemas.favorite import FavoriteCheckResponse, FavoriteAddRequest, FavoriteListResponse
from utils.auth import get_current_user

from config.db_config import get_databases
from sqlalchemy.ext.asyncio import AsyncSession


from utils.response import success_response

from crud.favorite import is_favorite, add_news_favorite, remove_news_favorite, get_user_favorites, clean_user_favorites

router=APIRouter(prefix="/api/favorite",tags=["favorite"])





@router.get('/check')
async def check_favorite(
    news_id: int = Query(..., alias='newsId'),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_databases),
):
    favorited = await is_favorite(user.id, news_id, db)  # 确保参数匹配
    return success_response('检查成功', data=FavoriteCheckResponse(is_favorite=favorited))



@router.post("/add")
async def add_favorite(
    data: FavoriteAddRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_databases),
):
    try:
        result = await add_news_favorite(db, user.id, data.news_id)
        return success_response("添加成功", result)
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise
@router.delete("/remove")
async def remove_favorite(
    news_id: int = Query(..., alias='newsId'),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_databases),
):
    result = await remove_news_favorite(db,user.id, news_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="未找到该收藏")
    return success_response("删除成功", data=result)


@router.get("/list")
async def get_favorite_list(
        page: int = Query(1, ge=1),
        page_size: int = Query(10, ge=1, le=100),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_databases),
):
    try:
        # 获取用户收藏列表
        rows,total = await get_user_favorites(db, user.id, page, page_size)

        favorite_list = [{
            **news.__dict__,
            "favorite_time": favorite_time,
            "favorite_id": favorite_id
            } for news, favorite_time, favorite_id in rows
        ]
        has_more = total > page * page_size

        data = FavoriteListResponse(list=favorite_list, total=total, hasMore=has_more)

        return success_response("获取成功", data=data)

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise

@router.delete("/clear")
async def clean_favorite(
    db: AsyncSession = Depends(get_databases),
    user: User = Depends(get_current_user)
):
    total = await clean_user_favorites(db, user.id)
    return success_response(f"成功删除{total}条记录", data=None)



