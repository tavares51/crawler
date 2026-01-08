from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
from .logger_config import blogger_logger as logger


class WebDriver:
    def __init__(self, headless=True):
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=chrome_options
        )

        self.wait = WebDriverWait(self.driver, 10)

    def fetch_page(self) -> str:
        return self.driver.page_source

    def apply_region_filter(self, region: str):
        try:
            self.driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(1)

            region_xpath = "//body/div/div/main/section/section/section/section/section[@data-testid='quick-access-menu']/div/div/div[@data-testid='filter-container']/div/div/div/div[@data-testid='carousel-container']/div/div[1]/div[1]/button[1]"
            region_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, region_xpath)))
            region_btn.click()

            init_checkbox = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[3]/main/section/section/section/section/section/div/div[3]/div/div[2]/div[1]/div/div/div/div[1]/div/div/div/section/div[1]/div[2]/label[1]/input")))
            self.driver.execute_script("arguments[0].click();", init_checkbox)
            time.sleep(1)

            search_input = self.wait.until(EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Search...']")))
            search_input.send_keys(region)
            time.sleep(1)

            ar_checkbox = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[3]/main/section/section/section/section/section/div/div[3]/div/div[2]/div[1]/div/div/div/div[1]/div/div/div/section/div[1]/div[2]/label/input")))
            self.driver.execute_script("arguments[0].click();", ar_checkbox)

            apply_btn = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, '/html/body/div[2]/div[3]/main/section/section/section/section/section/div/div[3]/div/div[2]/div[1]/div/div/div/div[1]/div/div/div/section/div[2]/button')))
            apply_btn.click()

            logger.info("Filtro aplicado com sucesso!")

        except Exception as e:
            logger.error(f"Error: {e}")

        finally:
            time.sleep(5)

    def close(self):
        if self.driver:
            self.driver.quit()
            logger.info("ChromeDriver closed.")
