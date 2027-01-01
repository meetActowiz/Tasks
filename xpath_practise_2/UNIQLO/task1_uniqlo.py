import json
from lxml import html
import requests
from datetime import datetime

scraped_at = datetime.now().strftime("%y-%m-%dT%H:%M:%S")
page = requests.get("https://www.uniqlo.com/jp/ja/products/E485735-000/00?colorDisplayCode=69&sizeDisplayCode=007")
tree = html.fromstring(page.content)

product_details = tree.xpath("string(//script[contains(text(),'window.__PRELOADED_STATE__')])").replace("window.__PRELOADED_STATE__ = ","")
json_arr = json.loads(product_details)
product_id = json_arr.get("pdp").get("product")
path = json_arr.get("entity",{}).get('pdpEntity').get(product_id).get('product')

style_id = path.get("l1Ids")[0]
variant_id = path.get("representative").get("communicationCode")
name = path.get('name')
desc = path.get("longDescription")
category = path.get("breadcrumbs").get("category").get("locale")
sub_category = path.get("breadcrumbs").get("subcategory").get("locale")
colour = path.get("representative").get("color").get("name")
size = path.get("representative").get("size").get("name")
material = path.get("composition")
# list price
price = path.get("prices").get("base").get("value")
curr = path.get("prices").get("base").get("currency").get("code")
promotion_available = bool(path.get("prices").get("promo"))
discount_check = path.get("productLifeCycleData").get("isDiscontinuedProduct")
promo_price = path.get("prices").get("promo").get("value")
# in stock
# stock status
url = tree.xpath("string(//link[@data-react-helmet='true']/@href)")
ratings = json_arr.get("review").get("review").get("rating").get("average")
rating_count = json_arr.get("review").get("review").get("rating").get("count")
img_path = path.get("images").get("main")
img_arr = []
for img in img_path.keys():
    img_arr.append(img_path[img].get("image"))


d = {
    "style_id" : style_id,
    "variant_id" : variant_id,
    "product_name" : name,
    "description" : desc,
    "category" : category,
    "subcategory" : sub_category,
    "colour" : colour,
    "size" : size,
    "material" : material,
    "selling_price" : price,
    "currency" : curr,
    "promotion_available" : promotion_available,
    "is_discounted" : discount_check,
    "promo_price" : promo_price,
    "variant_url" : url,
    "rating_average" : ratings,
    "review_count" : rating_count,
    "image_urls" : img_arr,
    "crawl_time" : scraped_at
}


with open("output_uniqlo.json","w",encoding="utf-8") as f:
    json.dump([d], f, indent=4, ensure_ascii=False)


# sizes_arr = path.get("sizes")
# sizes = []
# for s in sizes_arr:
#     sizes.append(s.get("name"))
# product_id = path.get("productId")
# available_colour = path.get("colors")
# ac_arr = []
# for c in available_colour:
#     ac_arr.append(c.get("name"))

