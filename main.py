# main.py
import asyncio
from web3_spider import Web3Spider
from ai_spider import AISpider

async def run_intelligence_system():
    # 使用异步上下文管理器确保资源释放
    async with Web3Spider("Web3-Monitor") as web3_crawler, \
               AISpider("AI-Monitor") as ai_crawler:
        
        print("\n--- 开始执行全网趋势情报抓取 ---\n")
        
        # 并发执行两个爬虫任务，极大提升效率
        web3_task = web3_crawler.scrape()
        ai_task = ai_crawler.scrape()
        
        # 等待所有任务完成
        web3_data, ai_data = await asyncio.gather(web3_task, ai_task)
        
        # 结果输出 (实际项目中可保存至数据库)
        for data in web3_data + ai_data:
            print(f"[{data.source}] {data.title} -> {data.url}")

if __name__ == "__main__":
    asyncio.run(run_intelligence_system())