# base_spider.py
import asyncio
import logging
from abc import ABC, abstractmethod
from typing import List, Any
from playwright.async_api import async_playwright, Browser, Page
from bs4 import BeautifulSoup
from config import settings
from models import ScrapedItem

# 配置全局日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class BaseSpider(ABC):
    def __init__(self, name: str):
        self.name = name
        self.logger = logging.getLogger(name)
        self.browser: Browser | None = None

    async def __aenter__(self):
        """异步上下文管理器：进入时启动浏览器"""
        self.playwright = await async_playwright().start()
        # 根据配置决定是否开启代理
        proxy = {"server": settings.PROXY_SERVER} if settings.PROXY_SERVER else None
        self.browser = await self.playwright.chromium.launch(headless=False, proxy=proxy)
        return self

    async def __aexit__(self, _exc_type, _exc_val, _exc_tb):
        """异步上下文管理器：退出时关闭资源"""
        if self.browser:
            await self.browser.close()
        await self.playwright.stop()

    async def fetch_page_with_retry(self, url: str) -> str:
        """
        带有指数退避策略的页面获取方法
        """
        page: Page = await self.browser.new_page(user_agent=settings.USER_AGENT)
        retries = 0
        while retries < settings.MAX_RETRIES:
            try:
                self.logger.info(f"正在尝试请求 (第{retries+1}次): {url}")
                await page.goto(url, timeout=settings.TIMEOUT, wait_until="domcontentloaded")
                content = await page.content()
                await page.close()
                return content
            except Exception as e:
                retries += 1
                wait_time = 2 ** retries  # 指数退避: 2s, 4s, 8s
                self.logger.error(f"请求失败: {e}。{wait_time}秒后重试...")
                await asyncio.sleep(wait_time)
        
        await page.close()
        raise Exception(f"在 {settings.MAX_RETRIES} 次尝试后依然无法获取页面: {url}")

    @abstractmethod
    async def scrape(self) -> List[ScrapedItem]:
        """子类必须实现的爬取解析逻辑"""
        pass