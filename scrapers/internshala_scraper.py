import requests
from bs4 import BeautifulSoup
from scrapers.base_scraper import BaseScraper


class InternshalaScraper(BaseScraper):

    def fetch_data(self):
        url = "https://internshala.com/internships"
        headers = {"User-Agent": "Mozilla/5.0"}
        return requests.get(url, headers=headers).text

    def parse_data(self, html):
        soup = BeautifulSoup(html, "html.parser")
        cards = soup.find_all("div", class_="individual_internship")

        print("Internshala cards:", len(cards))

        for card in cards:
            try:
                title_tag = card.find("a", class_="job-title-href")
                title = title_tag.text.strip() if title_tag else "N/A"

                link = "https://internshala.com" + title_tag["href"] if title_tag else "N/A"

                company_tag = card.find("p", class_="company-name")
                company = company_tag.text.strip() if company_tag else "N/A"

                location_tag = card.find("div", class_="row-1-item locations")
                location = location_tag.text.strip().replace("\n", " ") if location_tag else "N/A"

                stipend_tag = card.find("span", class_="stipend")
                stipend = stipend_tag.text.strip() if stipend_tag else "N/A"

                duration_tag = card.find("div", class_="row-1-item")
                duration = duration_tag.text.strip() if duration_tag else "N/A"

                self.jobs.append({
                    "title": title,
                    "company": company,
                    "location": location,
                    "stipend": stipend,
                    "duration": duration,
                    "link": link,
                    "source": "Internshala"
                })

            except Exception as e:
                print("Error:", e)