from .driver import WebDriver
from .parser_html import Parser
import pandas as pd
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from .logger_config import blogger_logger as logger


class Crawler:
    def __init__(self, url: str):
        self.url_base = url
        self.web_driver = WebDriver(headless=True)
        self.data = pd.DataFrame()
        logger.info(f"Crawler init with URL: {self.url_base}")

    def crawl(self, region: str) -> pd.DataFrame:
        try:
            logger.info(f"Initiating crawl for region: {region}")
            self.web_driver.driver.get(self.url_base)
            self.web_driver.apply_region_filter(region)
            df = self.scrape_all_pages()
            logger.info(
                f"Crawl end. Total rows: {len(df)}")
            self.data = df
            return df

        except Exception as e:
            logger.error(f"Error crawling: {e}", exc_info=True)

        finally:
            self.web_driver.close()
            logger.info("WebDriver closed successfully.")

    def scrape_all_pages(self) -> pd.DataFrame:
        all_data = []
        wait = WebDriverWait(self.web_driver.driver, 20)

        page_num = 1
        while True:
            logger.info(f"Processing page {page_num}...")
            try:
                wait.until(EC.presence_of_all_elements_located(
                    (By.CSS_SELECTOR, "table tbody tr")))
                page_source = self.web_driver.fetch_page()
                parser = Parser(page_source)
                rows = parser.soup.select("table tbody tr")

                data = []
                for row in rows:
                    cols = row.find_all("td")
                    if len(cols) >= 5:
                        data.append({
                            "symbol": cols[1].text.strip(),
                            "name": cols[2].text.strip(),
                            "price": cols[4].text.strip()
                        })

                if not data:
                    logger.info(
                        "No data found on this page. Ending scraping.")
                    break

                all_data.extend(data)
                logger.info(f"Total: {len(all_data)}")

                try:
                    next_button = self.web_driver.driver.find_element(
                        By.XPATH, '//*[@id="main-content-wrapper"]/section/div/div[5]/div[2]/div[3]/button[3]')
                    if not next_button.is_enabled():
                        logger.info("Button 'Next' disabled. End of list.")
                        break
                    self.web_driver.driver.execute_script(
                        "arguments[0].click();", next_button)
                    time.sleep(5)
                    page_num += 1

                except Exception:
                    logger.info("Button 'Next' not found or end of list.")
                    break

            except Exception as e:
                logger.error(
                    f"Error processing page {page_num}: {e}", exc_info=True)
                break

        return pd.DataFrame(all_data)

    def to_csv(self, output_dir: str, filename: str) -> bool:
        import os

        if self.data.empty:
            logger.warning("DataFrame is empty. No data to save.")
            return False

        if os.path.exists(output_dir) is False:
            os.makedirs(output_dir)

        self.data.to_csv(f"{output_dir}/{filename}", index=False)
        logger.info(filename + " saved successfully.")
        return True
