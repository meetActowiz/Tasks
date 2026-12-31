from lxml import html

with open('index.html','r',encoding='utf-8') as f:
    data=f.read()

tree=html.fromstring(data)
book_name=tree.xpath("string(//div[@class='product_price']/p[@class='price_color'])")
book_price=tree.xpath("//div[@class='product_price']//p[@class='price_color']/text()")
for i in book_price:
    print(i.strip())
