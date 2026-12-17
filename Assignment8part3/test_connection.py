import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_best-selling_video_games"

headers = {
    "User-Agent": "CMPS360-GameSalesProject/1.0 (contact: YOUR_EMAIL)"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("Status Code:", response.status_code)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Website retrieved successfully!")

    tables = soup.find_all("table", class_="wikitable")

    print("Tables found:", len(tables))

    for index, table in enumerate(tables):
        rows = table.find_all("tr")

        print(f"\nTable {index + 1}")
        print("Rows found:", len(rows))

        print("\nSample records:")

        for row in rows[:5]:
            print(row.get_text(" | ", strip=True))

except requests.exceptions.RequestException as error:
    print("Unable to retrieve website:", error)