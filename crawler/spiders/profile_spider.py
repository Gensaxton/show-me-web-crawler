import scrapy

class ProfileSpider(scrapy.Spider):
    name = "profile_spider"
    start_urls = ["https://github.com", "https://www.reddit.com"]

    def parse(self, response):
        yield {"url": response.url}
