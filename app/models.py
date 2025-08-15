from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import base
from zoneinfo import ZoneInfo

class URL(base):
    __tablename__ = 'urls'
    short_code = Column(String(6), primary_key=True, index=True)
    original_url = Column(String(2048), nullable=False)
    created_at = Column(DateTime, default=datetime.now(ZoneInfo("Europe/Moscow")))
    clicks = Column(Integer, default=0)