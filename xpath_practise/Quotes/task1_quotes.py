import json
from lxml import html
from datetime import datetime

with open("quotes_to_scrap.html", "r", encoding="utf-8") as f:
    data = f.read()

tree = html.fromstring(data)
x = tree.xpath("//div[@class='col-md-8']/div[@class='quote']")
arr = []
for i in x:
    d = {}
    Quote = i.xpath("string(.//span[@class ='text']/text())")
    Author = i.xpath("string(.//span//small[@class ='author']/text())")
    tag = i.xpath(".//div[@class ='tags']/a[@class = 'tag']/text()")
    scraped_at = datetime.now().strftime("%y-%m-%dT%H:%M:%S")

    result = {
        "Quote" : Quote,
        "Author" : Author,
        "Tag" : tag,
        "Scrapped_at" : scraped_at
    }
    arr.append(result)
with open("quote_page.json","w",encoding="utf-8") as f:
    json.dump(arr, f, indent=4, ensure_ascii=False)