# Video Game Sales Analytics Dashboard
# CMPS360 - Assignment 8 Part 3

import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path


# Page configuration
st.set_page_config(
    page_title="Video Game Sales Analytics",
    page_icon=":material/monitoring:",
    layout="wide"
)

# Custom dashboard styling
st.markdown(
    """
    <style>

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: #191F2B;
        border: 1px solid #30394A;
        border-radius: 12px;
        padding: 18px;
    }

    [data-testid="stMetricValue"] {
        font-weight: 600;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid #30394A;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# Load collected data
file_path = Path(__file__).parent / "games.csv"

try:
    df = pd.read_csv(file_path)

except (FileNotFoundError, pd.errors.EmptyDataError):
    st.error("No game data found. Run game_scraper.py first.")
    st.stop()


# Prepare additional data
decade_colors = {
    "1980s": "#60A5FA",
    "1990s": "#A78BFA",
    "2000s": "#34D399",
    "2010s": "#FBBF24",
    "2020s": "#F472B6"
}
df["Decade"] = (df["ReleaseYear"] // 10 * 10).astype(str) + "s"

min_year = int(df["ReleaseYear"].min())
max_year = int(df["ReleaseYear"].max())
max_sales = int(df["SalesMillions"].max())


# Dashboard title
st.markdown(
    """
    <p style="
        color: #60A5FA;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 2px;
        margin-bottom: 0;
    ">
        GAMING INDUSTRY / DATA ANALYTICS
    </p>
    """,
    unsafe_allow_html=True
)

st.title("Video Game Sales Analytics")

st.write(
    "Explore reported video game sales, publisher "
    "performance, historical trends, and game comparisons."
)

st.caption(
    f"{len(df)} game records | "
    f"{min_year}–{max_year} | "
    "Source: Wikipedia"
)

st.divider()


# Sidebar filters
st.sidebar.header("Dashboard Filters")
st.sidebar.divider()


def reset_filters():
    st.session_state.publisher = "All Publishers"
    st.session_state.year_range = (min_year, max_year)
    st.session_state.minimum_sales = 0


publisher = st.sidebar.selectbox(
    "Publisher",
    ["All Publishers"] + sorted(df["Publisher"].dropna().unique()),
    key="publisher"
)

year_range = st.sidebar.slider(
    "Release Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year),
    key="year_range"
)

minimum_sales = st.sidebar.slider(
    "Minimum Sales (Millions)",
    min_value=0,
    max_value=max_sales,
    value=0,
    step=5,
    key="minimum_sales"
)


# Apply filters
filtered_df = df.copy()

if publisher != "All Publishers":
    filtered_df = filtered_df[
        filtered_df["Publisher"] == publisher
    ]

filtered_df = filtered_df[
    filtered_df["ReleaseYear"].between(
        year_range[0], year_range[1]
    )
]

filtered_df = filtered_df[
    filtered_df["SalesMillions"] >= minimum_sales
]


# Filter information
st.sidebar.divider()

st.sidebar.caption(
    f"Showing {len(filtered_df)} of {len(df)} games"
)

st.sidebar.button(
    "Reset Filters",
    on_click=reset_filters,
    width="stretch"
)


# Check for empty results
if filtered_df.empty:
    st.warning("No games match the selected filters.")
    st.stop()


# Calculate dashboard metrics
total_games = len(filtered_df)
total_sales = filtered_df["SalesMillions"].sum()
average_sales = filtered_df["SalesMillions"].mean()
median_sales = filtered_df["SalesMillions"].median()

top_game = filtered_df.loc[
    filtered_df["SalesMillions"].idxmax()
]

total_publishers = filtered_df["Publisher"].nunique()


# KPI cards
st.header("Sales Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Games",
    total_games,
    border=True
)

col2.metric(
    "Combined Sales",
    f"{total_sales:,.2f}M",
    border=True
)

col3.metric(
    "Average Sales",
    f"{average_sales:,.2f}M",
    border=True
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Best-Selling Game",
    top_game["Title"],
    border=True
)

col5.metric(
    "Median Sales",
    f"{median_sales:,.2f}M",
    border=True
)

col6.metric(
    "Unique Publisher Entries",
    total_publishers,
    border=True
)

st.divider()


# Chart 1 - Top 10 best-selling games
top_games = filtered_df.nlargest(
    10, "SalesMillions"
).sort_values("SalesMillions")

game_chart = px.bar(
    top_games,
    x="SalesMillions",
    y="Title",
    orientation="h",
    color="SalesMillions",
    color_continuous_scale="Blues",
    title="Top 10 Best-Selling Games",
    labels={
        "SalesMillions": "Sales (Millions)",
        "Title": "Video Game"
    }
)

game_chart.update_layout(
    coloraxis_showscale=False,
    height=450
)

st.plotly_chart(
    game_chart,
    width="stretch"
)


# Chart 2 - Publisher sales distribution
publisher_sales = filtered_df.groupby(
    "Publisher", as_index=False
)["SalesMillions"].sum()

publisher_sales = publisher_sales.sort_values(
    "SalesMillions", ascending=False
)

# Keep top 5 publisher entries and group the rest
top_publishers = publisher_sales.head(5).copy()

other_sales = publisher_sales.iloc[5:]["SalesMillions"].sum()

if other_sales > 0:
    other = pd.DataFrame({
        "Publisher": ["Other Publishers"],
        "SalesMillions": [other_sales]
    })

    top_publishers = pd.concat(
        [top_publishers, other],
        ignore_index=True
    )

publisher_chart = px.pie(
    top_publishers,
    names="Publisher",
    values="SalesMillions",
    hole=0.45,
    title="Sales Distribution by Publisher"
)


# Chart 3 - Games by release decade
decade_data = filtered_df.groupby(
    "Decade", as_index=False
).size()

decade_data = decade_data.rename(
    columns={"size": "Games"}
)

decade_chart = px.bar(
    decade_data,
    color_discrete_map=decade_colors,
    x="Decade",
    y="Games",
    color="Decade",
    title="Games by Release Decade",
    labels={"Games": "Number of Games"}
)

decade_chart.update_layout(showlegend=False)


# Display charts side by side
chart1, chart2 = st.columns(2)

chart1.plotly_chart(
    publisher_chart,
    width="stretch"
)

chart2.plotly_chart(
    decade_chart,
    width="stretch"
)


# Chart 4 - Release year vs sales
scatter_chart = px.scatter(
    filtered_df,
    color_discrete_map=decade_colors,
    x="ReleaseYear",
    y="SalesMillions",
    color="Decade",
    hover_name="Title",
    hover_data=["Publisher", "Platform"],
    title="Release Year vs Lifetime Sales",
    labels={
        "ReleaseYear": "Release Year",
        "SalesMillions": "Sales (Millions)"
    }
)

st.plotly_chart(
    scatter_chart,
    width="stretch"
)

# Video game comparison tool
st.divider()
st.header("Video Game Comparison")

st.write(
    "Select two games to compare their sales "
    "and release information."
)

game_titles = sorted(df["Title"].unique())

left, right = st.columns(2)

game1 = left.selectbox(
    "Select First Game",
    game_titles,
    index=0,
    key="compare_game1"
)

game2 = right.selectbox(
    "Select Second Game",
    game_titles,
    index=1,
    key="compare_game2"
)

# Retrieve selected game records
first_game = df[df["Title"] == game1].iloc[0]
second_game = df[df["Title"] == game2].iloc[0]


# Display game information
def display_game(game):

    st.subheader(game["Title"])

    st.metric(
        "Reported Sales",
        f"{game['SalesMillions']:,.2f}M",
        border=True
    )

    st.write(f"**Rank:** {game['Rank']}")
    st.write(f"**Release Year:** {game['ReleaseYear']}")
    st.write(f"**Series:** {game['Series']}")
    st.write(f"**Platform:** {game['Platform']}")
    st.write(f"**Developer:** {game['Developer']}")
    st.write(f"**Publisher:** {game['Publisher']}")


with left:
    display_game(first_game)

with right:
    display_game(second_game)


# Calculate differences
sales_difference = abs(
    first_game["SalesMillions"] -
    second_game["SalesMillions"]
)

year_difference = abs(
    first_game["ReleaseYear"] -
    second_game["ReleaseYear"]
)

diff1, diff2 = st.columns(2)

diff1.metric(
    "Sales Difference",
    f"{sales_difference:,.2f}M",
    border=True
)

diff2.metric(
    "Release Year Difference",
    f"{year_difference} years",
    border=True
)


# Create comparison chart
comparison_data = pd.DataFrame({
    "Selection": ["First Game", "Second Game"],
    "Game": [game1, game2],
    "SalesMillions": [
        first_game["SalesMillions"],
        second_game["SalesMillions"]
    ]
})

comparison_chart = px.bar(
    comparison_data,
    x="SalesMillions",
    y="Game",
    color="Selection",
    orientation="h",
    text="SalesMillions",
    title="Game Sales Comparison",
    color_discrete_sequence=["#60A5FA", "#A78BFA"],
    labels={
        "SalesMillions": "Sales (Millions)",
        "Game": "Video Game"
    }
)

comparison_chart.update_traces(
    texttemplate="%{x:,.2f}M",
    textposition="outside",
    cliponaxis=False
)

comparison_chart.update_layout(
    showlegend=False,
    height=280,
    xaxis_range=[
        0,
        comparison_data["SalesMillions"].max() * 1.2
    ],
    yaxis=dict(autorange="reversed")
)

st.plotly_chart(
    comparison_chart,
    width="stretch"
)


# Display comparison result
if first_game["SalesMillions"] > second_game["SalesMillions"]:

    st.success(
        f"{game1} has {sales_difference:,.2f} million "
        f"more reported sales than {game2}."
    )

elif second_game["SalesMillions"] > first_game["SalesMillions"]:

    st.success(
        f"{game2} has {sales_difference:,.2f} million "
        f"more reported sales than {game1}."
    )

else:
    st.info("Both selections have equal reported sales.")

st.divider()

# Display collected game records
st.header("Video Game Records")

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True,
    column_config={
        "Rank": "Rank",
        "Title": "Game Title",
        "SalesMillions": st.column_config.NumberColumn(
            "Sales (Millions)",
            format="%.2f M"
        ),
        "ReleaseYear": st.column_config.NumberColumn(
            "Release Year",
            format="%d"
        ),
        "Platform": "Platform(s)",
        "Developer": "Developer(s)",
        "Publisher": "Publisher(s)"
    }
)


# Export filtered records
st.download_button(
    label="Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_games.csv",
    mime="text/csv"
)


# Data source and limitations
st.divider()

st.caption(
    "Data represents reported lifetime sales of selected "
    "best-selling video games, not the entire gaming industry. "
    "Some entries include multiple versions or publishers."
)

st.markdown(
    "Data Source: "
    "[Wikipedia - List of best-selling video games]"
    "(https://en.wikipedia.org/wiki/List_of_best-selling_video_games)"
)