from  datetime import datetime
from pydantic import BaseModel,Field,ConfigDict
from schemas.base import NewsItemBase

class HistoryAddRequest(BaseModel):
    news_id:int=Field(alias="newsId")


class HistoryListRequest(BaseModel):
    page:int = Field(alias="page")
    page_size:int=Field(alias="pageSize")

class HistoryAddResponse(BaseModel):
    id:int
    user_id:int=Field(alias="userId")
    news_id: int = Field(alias="newsId")
    view_time:datetime=Field(alias="viewTime")

    model_config = ConfigDict(populate_by_name=True, from_attributes=True)


class HistoryResponse(NewsItemBase):
    view_time: datetime = Field(alias="viewTime")
    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )



class HistoryListResponse(BaseModel):
    list: list[HistoryResponse]
    total: int
    has_more: bool = Field(alias="hasMore")

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True
    )

