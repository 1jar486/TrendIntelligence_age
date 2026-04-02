# web3_spider.py
from base_spider import BaseSpider
from models import ScrapedItem
from config import settings
from bs4 import BeautifulSoup

class Web3Spider(BaseSpider):
    async def scrape(self):
        html = await self.fetch_page_with_retry(settings.CHAINWIRE_URL)
        soup = BeautifulSoup(html, 'html.parser')
        results = []
        
        # 针对 Chainwire 的解析逻辑 (示例选择器，需根据实际页面调整)
        articles = soup.select('div.post-item')[:10] # 获取前10条
        for article in articles:
            title_tag = article.select_one('h2.post-title a')
            if title_tag:
                item = ScrapedItem(
                    title=title_tag.get_text(strip=True),
                    url=title_tag['href'],
                    source="Chainwire",
                    publish_date=article.select_one('span.date').get_text() if article.select_one('span.date') else "N/A"
                )
                results.append(item)
        
        self.logger.info(f"成功抓取 {len(results)} 条 Web3 资讯")
        return results