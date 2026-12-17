# Video Game Sales Analytics

## Project Description

Video Game Sales Analytics is a Python application that collects video game sales data from Wikipedia using web scraping. The collected data is processed, exported to a CSV file, and displayed through an interactive dashboard.

## Technology Stack

- Python 3.14
- Requests
- BeautifulSoup
- Pandas
- Streamlit
- Plotly
- HTML/CSS
- CSV
- Visual Studio Code
- GitHub

## Application Features

- Automated web scraping
- Data cleaning and processing
- 50 video game records
- Six dashboard performance indicators
- Five interactive charts
- Publisher, release year, and minimum sales filters
- Reset filters button
- Side-by-side video game comparison
- Interactive data table
- CSV export and download
- Custom dashboard theme
- Basic error handling

## Data Source

https://en.wikipedia.org/wiki/List_of_best-selling_video_games

## Project Files

- `game_scraper.py` - Collects and processes website data.
- `dashboard.py` - Displays the interactive dashboard.
- `test_connection.py` - Tests website connectivity.
- `games.csv` - Contains the collected data.
- `requirements.txt` - Required Python libraries.
- `.streamlit/config.toml` - Custom dashboard theme.
- `screenshots/` - Application testing screenshots.

## Installation

Install the required libraries:

```powershell
py -3.14 -m pip install -r requirements.txt
```

## Running the Application

Set a contact email for the website request:

```powershell
$env:SCRAPER_CONTACT = "your-email@example.com"
```

Run the web scraper:

```powershell
py -3.14 game_scraper.py
```

Launch the dashboard:

```powershell
py -3.14 -m streamlit run dashboard.py
```

The dashboard can also run directly using the existing CSV file.

## Testing

The application was tested by collecting website data, generating a CSV file, displaying dashboard statistics, and comparing different video games.

## Conclusion

This project demonstrates how Python can be used to automate data collection, process real-world information, and present meaningful results through an interactive dashboard.