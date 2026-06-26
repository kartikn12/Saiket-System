import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv
import json
import time

BASE_URL = "https://books.toscrape.com/"

RATING = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def get_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text

    except requests.exceptions.ConnectionError:
        print("Connection Error!")
    except requests.exceptions.Timeout:
        print("Request Timed Out!")
    except requests.exceptions.HTTPError as e:
        print("HTTP Error:", e)
    except Exception as e:
        print("Error:", e)

    return None


def parse_books(html):
    if html is None:
        return []

    soup = BeautifulSoup(html, "html.parser")

    books = []

    for item in soup.find_all("article", class_="product_pod"):

        title = item.h3.a["title"]

        price = item.find("p", class_="price_color").text.strip()

        availability = item.find(
            "p",
            class_="instock availability"
        ).get_text(strip=True)

        rating_class = item.find("p", class_="star-rating")["class"][1]

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating_class,
            "Rating_Number": RATING[rating_class]
        })

    return books


def next_page(html, current_url):
    soup = BeautifulSoup(html, "html.parser")

    next_button = soup.find("li", class_="next")

    if next_button:
        href = next_button.find("a")["href"]
        return urljoin(current_url, href)

    return None


def scrape_books():
    all_books = []

    url = BASE_URL
    page = 1

    while url:

        print(f"\nScraping Page {page}")

        html = get_page(url)

        if html is None:
            break

        books = parse_books(html)

        all_books.extend(books)

        print(f"Books Found: {len(books)}")

        url = next_page(html, url)

        page += 1

        time.sleep(1)

    return all_books


def display_books(books):

    print("\n" + "=" * 80)
    print("BOOK DETAILS")
    print("=" * 80)

    for i, book in enumerate(books, start=1):

        stars = "★" * book["Rating_Number"]

        print(f"\nBook {i}")
        print("-" * 40)
        print("Title        :", book["Title"])
        print("Price        :", book["Price"])
        print("Availability :", book["Availability"])
        print("Rating       :", stars)


def save_csv(books):

    with open("books.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=books[0].keys())

        writer.writeheader()

        writer.writerows(books)

    print("\nbooks.csv created successfully.")


def save_json(books):

    with open("books.json", "w", encoding="utf-8") as file:

        json.dump(books, file, indent=4)

    print("books.json created successfully.")


def statistics(books):

    prices = []

    for book in books:

        price = "".join(
            ch for ch in book["Price"]
            if ch.isdigit() or ch == "."
        )

        prices.append(float(price))

    average = sum(prices) / len(prices)

    print("\n" + "=" * 40)
    print("STATISTICS")
    print("=" * 40)
    print("Total Books :", len(books))
    print("Average Price :", round(average, 2))
    print("Highest Price :", max(prices))
    print("Lowest Price :", min(prices))


def main():

    print("=" * 80)
    print("ADVANCED WEB SCRAPER")
    print("=" * 80)

    print("\n1. Scrape First Page")
    print("2. Scrape All Pages")

    choice = input("\nEnter Choice: ")

    if choice == "2":

        books = scrape_books()

    else:

        html = get_page(BASE_URL)

        books = parse_books(html)

    if not books:

        print("No books found.")

        return

    display_books(books)

    statistics(books)

    save_csv(books)

    save_json(books)

    print("\nFinished Successfully.")


if __name__ == "__main__":
    main()