import scrapy

class PythonSpider(scrapy.spiders.Spider):
    name = 'quotes'
    start_urls = ['http://quotes.toscrape.com']

    def parse(self, response):  # noqa
        for quote in response.css('div.quote'):
            dict_for_data = {'text': None,'author': None,'tags': None}
            dict_for_data['text'] = quote.css('span.text::text').get()
            dict_for_data['author'] = quote.css('span small::text').get()
            dict_for_data['tags'] = quote.css('div.tags a.tag::text').getall()
            yield dict_for_data
        next_page = response.css('li.next a::attr(href)').get()
        if next_page is not None:
            yield response.follow(next_page, self.parse)