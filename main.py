from src.crawler import Crawler
from config import BASE_URL, OUTPUT_DIR
import datetime
from src.logger_config import blogger_logger as logger

if __name__ == "__main__":
    crawler = Crawler(url=BASE_URL)
    region = "Argentina"
    _ = crawler.crawl(region=region)
    crawler.to_csv(
        output_dir=OUTPUT_DIR,
        filename=f"crawler_output_{region}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    )

