# ai_spider.py
from base_spider import BaseSpider
from models import ScrapedItem
from config import settings
from bs4 import BeautifulSoup

class AISpider(BaseSpider):
    async def scrape(self):
        html = await self.fetch_page_with_retry(settings.ARXIV_AI_URL)
        soup = BeautifulSoup(html, 'html.parser')
        results = []
        
        # Arxiv 的解析逻辑
        dl_list = soup.select_one('dl#articles')
        if not dl_list: return []
        
        titles = dl_list.select('div.list-title')[:10]
        links = dl_list.select('span.list-identifier a[title="Abstract"]')[:10]
        
        for title_tag, link_tag in zip(titles, links):
            item = ScrapedItem(
                title=title_tag.get_text(strip=True).replace('Title: ', ''),
                url=f"https://arxiv.org{link_tag['href']}",
                source="Arxiv-AI"
            )
            results.append(item)
            
        self.logger.info(f"成功抓取 {len(results)} 条 AI 论文")
        return results