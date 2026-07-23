import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/catalogue/category/books/mystery_3/"

pages = [
    "index.html",
    "page-3.html"
]

books = []

for page in pages:

    url = urljoin(base_url, page)

    response = requests.get(url)

    if response.status_code != 200:
        print(f"{page} not found")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        availability = book.find(
            "p",
            class_="instock availability"
        ).get_text(strip=True)

        rating = book.find(
            "p",
            class_="star-rating"
        )["class"][1]

        product_url = urljoin(url, book.h3.a["href"])

        books.append({
            "Page": page,
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Product URL": product_url
        })

df = pd.DataFrame(books)

df.to_csv(
    "mystery_books.csv",
    index=False,
    encoding="utf-8-sig"
)

print(df)
print("CSV File Created Successfully!")