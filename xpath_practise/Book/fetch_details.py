from lxml import html
from datetime import datetime
import json

with open("book_page.html","r",encoding="utf-8") as f:
    data = f.read()
a = []
tree = html.fromstring(data)
d = {}
info = {}
d["name"] = tree.xpath("string(//div[@class='col-sm-6 product_main']/h1)").strip()
d["currency"] = tree.xpath("string(//div[@class='col-sm-6 product_main']/p[@class='price_color'])").strip()[0]
d["price"] = float(tree.xpath("string(//div[@class='col-sm-6 product_main']/p[@class='price_color'])").strip()[1:])
d["image"] = "https://books.toscrape.com/"+tree.xpath("string(//div[@class='item active']//img/@src)")
d["description"] = tree.xpath("string(//div[@id='product_description']/following-sibling::p)")

mainclass = tree.xpath("//table[@class='table table-striped']/tr")

for lising_r in mainclass:
    k = lising_r.xpath(".//th/text()")
    v = lising_r.xpath(".//td/text()")
    if v and k:
        if "".join(v).isnumeric():
            info["".join(k)] = int("".join(v))
        else:
            info["".join(k)] = "".join(v)
    else:
        info["".join(k)] = ""

# base_keys=tree.xpath("//table[@class='table table-striped']/tr/th/text()")
# base_value=tree.xpath("//table[@class='table table-striped']/tr/td/text()")

# for i in range(len(base_keys)):
#
#     info[base_keys[i].strip()] = base_value[i].strip()
d["product_information"] = info
d["scraped_at"] = str(datetime.now().isoformat())
a.append(d)
with open("book_detail.json","w",encoding="utf-8") as f:
    json.dump(a, f,indent=4, ensure_ascii=False)