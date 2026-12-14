from datetime import datetime
from sqlalchemy import UniqueConstraint, Index, Integer, ForeignKey, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, MappedColumn
from models.news import News
from models.users import User


class Base(DeclarativeBase):
    pass




class History(Base):
    """
    用户浏览历史类
    """
    __tablename__ = "history"

    # 定义索引和约束
    __table_args__ = (
        UniqueConstraint('user_id', 'news_id', name='user_news_unique'), # 唯一约束
        Index('fk_favorite_user_idx', 'user_id'),
        Index('fk_favorite_news_idx','news_id')
    )


    id: Mapped[int] = MappedColumn(Integer, primary_key=True, autoincrement=True, comment="收藏ID")

    # 关联用户ID
    user_id: Mapped[int] = MappedColumn(Integer, ForeignKey(User.id, ondelete="CASCADE"), nullable=False,
                                        comment="用户ID")

    # 关联新闻ID
    news_id: Mapped[int] = MappedColumn(Integer, ForeignKey(News.id, ondelete="CASCADE"), nullable=False,
                                        comment="新闻ID")

    # 观看时间
    view_time: Mapped[datetime] = MappedColumn(DateTime, default=datetime.now, comment="观看时间")

    def __repr__(self):
        return f"History(id={self.id}, user_id={self.user_id}, news_id={self.news_id}, created_at={self.view_time})"
