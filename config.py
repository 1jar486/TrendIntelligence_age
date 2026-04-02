# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # 爬虫基础配置
    USER_AGENT: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    TIMEOUT: int = 30000  # Playwright 使用毫秒
    MAX_RETRIES: int = 3
    PROXY_SERVER: str | None = None  # 例如: "http://127.0.0.1:7890"

    # 目标 URL
    CHAINWIRE_URL: str = "https://chainwire.org/"
    ARXIV_AI_URL: str = "https://arxiv.org/list/cs.AI/recent"

    class Config:
        env_file = ".env"

settings = Settings()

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