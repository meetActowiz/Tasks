import json

from lxml import html

with open("product.html", "r", encoding="utf-8") as f:
    data = f.read()

tree = html.fromstring(data)
main_arr = []
d = {}
f = tree.xpath("//script[contains(@id,'product-json-ld')]/text()")[0]
l = json.loads(f)
# //p[contains(., 'error')]
# g = tree.xpath("string(//script[@data-tsr-stream-part='']con)")
# print(g)

d["url"] = tree.xpath("string(//meta[@property='og:url']/@content)")
d["sku"] = l['sku']
d["currency"] = tree.xpath("string(//span[@class='_currency_1u3uk_25 _currencyOverride_6r7vn_6 _isCurrencySymbol_1u3uk_34']/text())")
d["brand"] = l.get("brand",{}).get("name",{})
d["mrp"] = l.get("offers",{}).get("price",{})
try:
    d["title"] = l.get("additionalProperty",{})[0].get("value",{})
except:
    d["title"] = None

d["size"] = l.get("size",{})
# selling_price
# discount
d["images"] = l.get('image',{})
# select option
n = tree.xpath("//table[@class='_factsTable_1kjew_103']//tbody/tr[@class='_tableRow_1kjew_57']")
nf = {}
overview = []
for i in n:
    k = i.xpath("string(.//td[@class='_nutrientCell_1kjew_76']/span/text())").split('/')[0].replace('  ','').replace('\n',' ')
    v = i.xpath(".//td[@class='_valueCell_1kjew_88']/span/text()")
    nf[k] = {}
    nf[k]["Per serving"] = v[0].replace('  ','').replace('\n','')
    nf[k]["daily_value"] = v[1].replace('  ','').replace('\n','') if len(v) > 2 else None
    overview.append(k)
    overview.append(v[0].replace(' ','').replace('\n','') if len(v) > 1 else None)
    overview.append(v[1].replace(' ','').replace('\n','') if len(v)> 2 else None)
d["nutrition_facts"] = nf
d["overview"] = overview
ap = l.get("additionalProperty",{})
specs = {}
for i in ap:
    specs[i['name']] = i['value']
specs["Country of Origin"] = l.get("countryOfOrigin",{}).get("name",{})
# specs = {
#     "Size Unit" : l["additionalProperty"][5]["value"],
#     "Product Ingredients" : l["additionalProperty"][0]["value"],
#     "Dietary Needs" : l["additionalProperty"][1]["value"],
#     "Storage Requirements" : l["additionalProperty"][2]["value"],
#     "Product Packaging" : l["additionalProperty"][3]["value"],
#     "Size" : l["additionalProperty"][4]["value"],
#     "Item Pack Quantity" : l["additionalProperty"][5]["value"],
#     "Country of Origin" : l["countryOfOrigin"]["name"]
# }
d["specifications"] = specs
note = tree.xpath("string(//div[@class='_content_oi848_34 _hidden_oi848_40']//section[@class='_wrapper_1kjew_9']//div[@class='_header_1kjew_19']//span[@class='_servingInfo_1kjew_33'])").replace('    ','').replace('\n','')
d['serving_note'] = note
main_arr.append(d)

with open("product_output.json", "w", encoding="utf-8") as f:
    json.dump(main_arr,f, indent=4, ensure_ascii=False)