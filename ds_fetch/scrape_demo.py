import requests
from datetime import datetime
from bs4 import BeautifulSoup

url = "https://www.arukereso.hu/alaplap-c3128/?start=25"
response = requests.get(url)

filename = f"page_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

html = response.text

with open(filename, "w", encoding="utf-8") as f:
    f.write(html)

soup = BeautifulSoup(html, "html.parser")
product_containers = soup.find_all("div", class_="product-box-container")

product_links = []

for container in product_containers:
    a_tag = container.find("a", class_="image")
    if a_tag and "href" in a_tag.attrs:
        link_to_details = a_tag["href"]
        if "https://www.arukereso.hu/Jump.php?" in link_to_details:
            print("Product only available on one website, looking for hidden link!")
            hidden_a = container.find("a", class_="ak-info hidden-xs")
            link_to_details = hidden_a["href"]
        
        product_links.append(link_to_details)    
        
    else:
        print("Error while finding the href inside the div.")
    
for link in product_links:
    print(link)
    