# Video Game Sales Analyzer

import os
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from io import StringIO

URL = "https://en.wikipedia.org/wiki/List_of_best-selling_video_games"
CSV_FILE = Path(__file__).parent / "games.csv"


# Retrieve and process website data
def collect_data():

    contact = os.getenv("SCRAPER_CONTACT")

    if not contact:
        raise ValueError("Please set SCRAPER_CONTACT first.")

    headers = {
        "User-Agent": f"CMPS360-GameAnalyzer/1.0 ({contact})"
    }

    response = requests.get(
        URL,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    print("Website connection successful!")

    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table", class_="wikitable")

    if table is None:
        raise ValueError("Video game table was not found.")

    # Remove citation references
    for reference in table.find_all("sup"):
        reference.decompose()

    # Convert HTML table into a Pandas DataFrame
    df = pd.read_html(StringIO(str(table)))[0]

    # Rename columns
    df.columns = [
        "Rank",
        "Title",
        "SalesMillions",
        "Series",
        "Platform",
        "ReleaseYear",
        "Developer",
        "Publisher",
        "Reference"
    ]

    # Remove unnecessary columns
    df = df.drop(columns=["Reference"])

    # Convert sales and release years into numeric values
    df["SalesMillions"] = pd.to_numeric(
        df["SalesMillions"].astype(str).str.replace(",", ""),
        errors="coerce"
    )

    df["ReleaseYear"] = pd.to_numeric(
        df["ReleaseYear"],
        errors="coerce"
    )

    # Remove incomplete records
    df = df.dropna(
        subset=["Title", "SalesMillions", "ReleaseYear"]
    )

    df["ReleaseYear"] = df["ReleaseYear"].astype(int)

    if len(df) < 10:
        raise ValueError("Not enough valid records collected.")

    # Sort games by total sales
    df = df.sort_values(
        by="SalesMillions",
        ascending=False
    ).reset_index(drop=True)

    return df


# Analyze collected information
def analyze_data(df):

    total_games = len(df)
    total_sales = df["SalesMillions"].sum()
    average_sales = df["SalesMillions"].mean()

    top_game = df.loc[df["SalesMillions"].idxmax()]

    print("\n" + "=" * 50)
    print("         VIDEO GAME SALES ANALYZER")
    print("=" * 50)

    print(f"Games Collected: {total_games}")
    print(f"Combined Sales: {total_sales:,.2f} million")
    print(f"Average Sales: {average_sales:,.2f} million")
    print(f"Best-Selling Game: {top_game['Title']}")
    print(f"Highest Sales: {top_game['SalesMillions']} million")
    print(f"Unique Publisher Entries: {df['Publisher'].nunique()}")

    print("\nTOP 10 BEST-SELLING GAMES")
    print("-" * 50)

    print(
        df.head(10)[
            ["Title", "SalesMillions", "ReleaseYear"]
        ].to_string(index=False)
    )


# Export data to CSV
def export_data(df):

    df.to_csv(CSV_FILE, index=False)

    print("\n" + "-" * 50)
    print("Data exported successfully to games.csv")
    print(f"Total records saved: {len(df)}")


# Main application
def main():

    try:
        games = collect_data()

        analyze_data(games)

        export_data(games)

    except requests.exceptions.RequestException as error:
        print("Website connection failed:", error)

    except ValueError as error:
        print("Data processing error:", error)

    except OSError as error:
        print("File error:", error)


if __name__ == "__main__":
    main()