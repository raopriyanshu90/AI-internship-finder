import requests
from scrapers.base_scraper import BaseScraper


class RemoteOKScraper(BaseScraper):

    def fetch_data(self):
        url = "https://remoteok.com/api"
        return requests.get(url).json()

    def parse_data(self, data):
        print("Fetching RemoteOK jobs...")

        for job in data[1:]:
            try:
                self.jobs.append({
                    "title": job.get("position", "N/A"),
                    "company": job.get("company", "N/A"),
                    "location": "Remote",
                    "stipend": "N/A",
                    "duration": "N/A",
                    "link": "https://remoteok.com" + job.get("url", ""),
                    "source": "RemoteOK"
                })
            except Exception as e:
                print("Error:", e)