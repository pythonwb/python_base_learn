from pydantic import BaseModel,Field,ConfigDict

from datetime import datetime
from typing import List, Optional

from schemas.base import NewsItemBase


class FavoriteCheckResponse(BaseModel):
    is_favorite: bool = Field(..., alias="isFavorite")

    model_config = {
        "populate_by_name": True  # 允许构造时用 is_favorite 或 isFavorite
    }


class FavoriteAddRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")



class FavoriteDeleteRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")





class FavoriteListRequest(BaseModel):
    page: int = Field(1, ge=1, description="页码，默认为1")
    pageSize: int = Field(10, ge=1, le=100, description="每页条数，默认为10，最大值为100")


#规划两个类: 一个是新闻模型类 + 收藏的模型类

class FavoriteNewsResponse(NewsItemBase):
    favorite_id: int = Field(..., alias="favoriteId")
    favorite_time: datetime = Field(..., alias="favoriteTime")

    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )



class FavoriteListResponse(BaseModel):
    list: List[FavoriteNewsResponse]
    total: int
    hasMore: bool=Field(alias="hasMore")
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True
    )
