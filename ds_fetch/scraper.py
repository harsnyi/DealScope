import json
import os
import random
import time
from datetime import date

import requests
from bs4 import BeautifulSoup

class Scraper:
    def __init__(self, categories, max_retries=3, min_delay=1, max_delay=2):
        self.d = date.today().strftime("%Y_%m_%d")
        self.categories = categories
        self.max_retries = max_retries
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.session = requests.Session()

    def fetch_page(self, url, category="default", save=False, output_path=None):
        base_delay = 2
        max_delay = 30

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                html = response.text

                if save and output_path:
                    filename = url.split("/")[-2] + ".html"
                    category_folder = os.path.join(output_path, category)
                    os.makedirs(category_folder, exist_ok=True)
                    filepath = os.path.join(category_folder, filename)

                    with open(filepath, "w", encoding="utf-8") as f:
                        f.write(html)

                return html

            except requests.RequestException as e:
                delay = min(max_delay, base_delay * (2 ** (attempt - 1)))
                jitter = random.uniform(0, delay * 0.3)
                sleep_time = delay + jitter

                # logger.warning(
                #     f"Attempt {attempt}/{self.max_retries} failed for {url[:15]}: {e}. "
                #     f"Retrying in {sleep_time:.2f}s..."
                # )

                time.sleep(sleep_time)

        # logger.warning(f"Failed to fetch {url} after {self.max_retries} attempts.")
        return None

    def run(self):
        #pages = ["", "?start=25", "?start=50", "?start=75", "?start=100", "?start=125"]
        pages=[""]
        self.summary = {}
        self.summary["listings"] = {"failed_listing_pages": []}

        for category in self.categories:
            # logger.info(f"Scraping {category['name']} at {category['url']}...")

            category_name = category["name"]

            self.summary[category_name] = {
                "total": 0,
                "success": 0,
                "failed": 0,
                "failed_urls": [],
            }

            for page in pages:
                url = category["url"] + page
                html = self.fetch_page(url)
                if html:
                    soup = BeautifulSoup(html, "html.parser")
                    product_containers = soup.find_all(
                        "div", class_="product-box-container"
                    )

                    for container in product_containers:
                        a_tag = container.find("a", class_="image")
                        if a_tag and "href" in a_tag.attrs:
                            link_to_details = a_tag["href"]
                            if "https://www.arukereso.hu/Jump.php?" in link_to_details:
                                hidden_a = container.find(
                                    "a", class_="ak-info hidden-xs"
                                )
                                link_to_details = hidden_a["href"]

                            tmp_base = "/tmp/output"
                            html = self.fetch_page(
                                link_to_details,
                                category=category["name"],
                                save=True,
                                output_path=f"{tmp_base}/{self.d}",
                            )
                            
                            self.summary[category_name]["total"] += 1

                            if html:
                                self.summary[category_name]["success"] += 1
                            else:
                                # logger.warning(f"Error while fetching page: {link_to_details[:15]}")
                                self.summary[category_name]["failed"] += 1
                                self.summary[category_name]["failed_urls"].append(
                                    link_to_details
                                )

                            delay = random.uniform(self.min_delay, self.max_delay)
                            time.sleep(delay)
                        else:
                            pass
                            # logger.warning("Error while finding the href inside the div.")
                else:
                    # logger.warning(f"Error while fetching the category page with {url[:15]}.")
                    self.summary["listings"]["failed_listing_pages"].append(url)

                delay = random.uniform(self.min_delay, self.max_delay)
                time.sleep(delay)

    def save_summary(self):
        with open(f"output/scraping_summary_{self.d}.json", "w") as f:
            json.dump(self.summary, f, indent=2)
