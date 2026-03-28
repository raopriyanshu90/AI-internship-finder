import requests
from scrapers.base_scraper import BaseScraper


class RemotiveScraper(BaseScraper):

    def fetch_data(self):
        return requests.get("https://remotive.com/api/remote-jobs").json()

    def parse_data(self, data):
        print("Fetching Remotive jobs...")

        for job in data.get("jobs", []):
            title = job.get("title", "").lower()

            if not any(k in title for k in ["intern", "junior", "entry"]):
                continue

            self.jobs.append({
                "title": job.get("title", "N/A"),
                "company": job.get("company_name", "N/A"),
                "location": "Remote",
                "stipend": "N/A",
                "duration": "N/A",
                "link": job.get("url", "N/A"),
                "source": "Remotive"
            })