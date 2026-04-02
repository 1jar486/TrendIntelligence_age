# models.py
from pydantic import BaseModel, HttpUrl
from typing import Optional

class ScrapedItem(BaseModel):
    """定义爬取数据的统一格式"""
    title: str
    url: HttpUrl
    publish_date: Optional[str] = "N/A"
    source: str  # 标记数据来源 (Web3 或 AI)
    summary: Optional[str] = None