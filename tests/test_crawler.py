import unittest
from src.crawler import Crawler
from config import BASE_URL
import pandas as pd
import datetime


class TestCrawler(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base_url = BASE_URL
        cls.crawler = Crawler(cls.base_url)
        cls.region = "Argentina"
        cls.df = cls.crawler.crawl(region=cls.region)

    @classmethod
    def tearDownClass(cls):
        cls.crawler.web_driver.close()

    def test_crawl_argentina(self):
        self.assertIsInstance(self.df, pd.DataFrame)
        self.assertFalse(self.df.empty)
        self.assertIn("symbol", self.df.columns)
        self.assertIn("name", self.df.columns)
        self.assertIn("price", self.df.columns)

    def test_to_csv(self):
        output_dir = "tests/output"
        file_path = self.crawler.to_csv(
            output_dir=output_dir,
            filename=f"crawler_output_{self.region}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        self.assertTrue(file_path)


if __name__ == "__main__":
    unittest.main()
