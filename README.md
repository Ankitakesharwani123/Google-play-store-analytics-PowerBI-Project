# App Insights Unlocked — Google Play Store Analytics

An end-to-end data analytics portfolio project using the supplied Google Play Store dataset. It includes data cleaning, exploratory analysis, answers to the project brief's basic/medium/advanced questions, charts, and an interactive Streamlit dashboard.

## Business problem

Understand what is associated with app success: ratings, app category, installs, reviews, app size, price, content rating, and update activity. Translate findings into product, engineering, and marketing recommendations.

## Project structure

```text
google-play-store-app-insights/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── googleplaystore_raw.csv
│   └── googleplaystore_cleaned.csv
├── notebooks/
│   └── google_play_store_analysis.ipynb
├── reports/
│   ├── analysis_report.md
│   └── figures/
│       ├── category_ratings.png
│       ├── reviews_by_type.png
│       ├── top_categories_installs.png
│       └── update_trend.png
└── src/
    └── clean_data.py
```

## Tools and skills demonstrated

- Python, pandas, NumPy
- Data cleaning and preprocessing
- Exploratory data analysis (EDA)
- KPI development and group-by analysis
- Correlation and binned analysis
- Matplotlib visualizations
- Streamlit and Plotly interactive dashboard
- Business interpretation and recommendations

## Run locally

Use Python 3.10+.

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-USERNAME/google-play-store-app-insights.git
cd google-play-store-app-insights

# 2. Create and activate a virtual environment (optional but recommended)
python -m venv .venv

# Windows PowerShell:
.venv\Scripts\Activate.ps1

# macOS/Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the interactive dashboard
streamlit run app.py
```

Open the local URL printed by Streamlit (usually http://localhost:8501).

## Run the cleaning pipeline

From the project root:

```bash
python src/clean_data.py
```

This recreates `data/googleplaystore_cleaned.csv` from the raw CSV.

## Explore the analysis notebook

```bash
jupyter notebook notebooks/google_play_store_analysis.ipynb
```

Run the notebook cells from top to bottom. The notebook can load the raw CSV from either the project root or its `data/` folder.

## Headline results from this supplied file

- 10,357 cleaned app records across 33 categories.
- Mean rating: approximately 4.19/5.
- 6,947 records have a rating of 4.0 or higher.
- Games, Communication, Social, Productivity, and Tools lead the summed install-bucket proxy.
- Install lower-bound values and ratings have a very weak Pearson correlation (approximately 0.05).

See [`reports/analysis_report.md`](reports/analysis_report.md) for the full findings and recommendations.

## Important data limitations

1. Installs are stored as rounded labels such as `1,000+`. The numeric helper field represents the lower bound, not exact installs.
2. Review count is available, but review text is not. Sentiment analysis cannot be performed from this file.
3. There is only one last-updated date per app record. Average time between updates cannot be calculated without historical version dates.
4. Revenue, conversion, retention, active users, ad impressions, and uninstall data are absent. Do not treat installs as revenue.
5. The dataset is historical and most records were last updated in or before 2018. Do not use it as a current market benchmark.

## Data cleaning decisions

- Removed exact duplicate rows.
- Removed one malformed row where `Category` was `1.9` and the remaining fields were shifted.
- Parsed reviews, installs, and prices as numeric values.
- Converted app size to MB (`k` converted to MB); device-dependent sizes remain null.
- Parsed `Last Updated` into datetime.
- Kept missing ratings as missing; invalid ratings outside 0–5 are excluded from rating calculations.
- Repeated app names remain where rows differ; these may represent different source records/snapshots.

## Suggested GitHub repository description

`End-to-end Google Play Store app analytics project using Python, pandas, data visualization, and an interactive Streamlit dashboard to explore app ratings, installs, reviews, pricing, size, and category trends.`

## Suggested topics

`data-analysis` `python` `pandas` `eda` `google-play-store` `streamlit` `plotly` `data-visualization` `business-intelligence`
