import requests
from scrapers.base_scraper import BaseScraper


class HNScraper(BaseScraper):

    def fetch_data(self):
        return requests.get("https://hacker-news.firebaseio.com/v0/jobstories.json").json()[:20]

    def parse_data(self, ids):
        print("Fetching HackerNews jobs...")

        for job_id in ids:
            job = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{job_id}.json").json()

            title = job.get("title", "").lower()

            if not any(k in title for k in ["intern", "junior", "entry"]):
                continue

            self.jobs.append({
                "title": job.get("title", "N/A"),
                "company": "Unknown",
                "location": "Remote",
                "stipend": "N/A",
                "duration": "N/A",
                "link": job.get("url", "N/A"),
                "source": "HackerNews"
            })