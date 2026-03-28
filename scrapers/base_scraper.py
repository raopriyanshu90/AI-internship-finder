class BaseScraper:
    def __init__(self):
        self.jobs = []

    def fetch_data(self):
        pass

    def parse_data(self, html):
        pass

    def run(self):
        html = self.fetch_data()
        self.parse_data(html)
        return self.jobs