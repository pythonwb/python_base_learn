from fastapi import APIRouter,Depends,HTTPException,status,Query,Path
from  sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_databases
from crud.history import add_news_history, get_news_history_list, remove_news_history, clear_news_history
from models.users import User
from schemas.history import HistoryAddRequest, HistoryResponse, HistoryListRequest, HistoryListResponse, \
    HistoryAddResponse
from utils.auth import get_current_user
from utils.response import success_response

router = APIRouter(prefix="/api/history",tags=["history"])



@router.post("/add")
async def add_history( data:HistoryAddRequest,
                       db:AsyncSession = Depends(get_databases),
                      user:User=Depends(get_current_user)
                      ):
    try:
        result = await add_news_history(db,user.id,data.news_id)

        return success_response(message="添加成功",data=HistoryAddResponse.model_validate(result))
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise


@router.get("/list")
async def get_history_list(page: int = Query(1, ge=1),
                           page_size: int = Query(10, ge=1, le=100),
                           db: AsyncSession = Depends(get_databases),
                           user: User = Depends(get_current_user)):

    try:

        histo_all,history_count= await get_news_history_list(db,user_id=user.id,page=page,page_size=page_size)
        his_lst=[
            {
                **news.__dict__,
                'viewTime':view_time
            }
            for news,history_id,view_time in histo_all
        ]

        has_More = history_count > page_size *page

        return success_response(message="获取成功",data=HistoryListResponse(list=his_lst,total=history_count,hasMore=has_More))
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise


# 删除单条历史浏览记录
@router.delete("/delete/{history_id}") #  这里前端代码存在问题,实际传入的news_id，后端接收的是实际传入的news_id
async def remove_history( history_id:int=Path(...,alias="history_id"),
                          db:AsyncSession = Depends(get_databases),
                          user:User=Depends(get_current_user)
                          ):
      try:
          print(f'history_id:{history_id},user_id:{user.id}')
          result= await remove_news_history(db,history_id,user.id)

          if not result:
              raise HTTPException(
                  status_code=404,
                  detail="历史记录不存在"
              )

          return success_response(
              message="删除成功",
              data=None
          )
      except Exception as e:
          import traceback
          traceback.print_exc()
          raise



#清空浏览历史
@router.delete("/clear")
async def clear_history( db:AsyncSession = Depends(get_databases),
                          user:User=Depends(get_current_user)
                          ):
      try:
          result= await clear_news_history(db,user.id)

          return success_response(
              message="清空成功",
              data=None
          )
      except Exception as e:
          import traceback
          traceback.print_exc()
          raise