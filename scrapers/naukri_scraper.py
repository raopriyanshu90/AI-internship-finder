from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from scrapers.base_scraper import BaseScraper
import time


class NaukriScraper(BaseScraper):

    def fetch_data(self):
        options = Options()
        options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"

        service = Service(r"C:\Users\raopr\OneDrive\Desktop\internship_finder\geckodriver.exe")

        driver = webdriver.Firefox(service=service, options=options)

        driver.get("https://www.naukri.com/internship-jobs")

        # 🔥 WAIT for page
        time.sleep(6)

        # 🔥 SCROLL slowly (important)
        for i in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

        return driver

    def parse_data(self, driver):
        print("Fetching Naukri jobs...")

        # 🔥 Try multiple selectors
        cards = driver.find_elements(By.CSS_SELECTOR, "article")
        
        # fallback
        if len(cards) == 0:
            cards = driver.find_elements(By.CSS_SELECTOR, "div.jobTuple")

        print("Naukri cards found:", len(cards))

        for card in cards:
            try:
                title = card.find_element(By.TAG_NAME, "a").text
                company = card.find_element(By.CLASS_NAME, "subTitle").text
                location = card.find_element(By.CLASS_NAME, "location").text

                job_data = {
                    "title": title,
                    "company": company,
                    "location": location,
                    "stipend": "N/A",
                    "duration": "N/A",
                    "source": "Naukri"
                }

                self.jobs.append(job_data)

            except Exception as e:
                print("Error:", e)

        driver.quit()