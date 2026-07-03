# 🦠 COVID-19 Impact & Awareness Dashboard

An interactive Streamlit dashboard for exploring global COVID-19 case and death data, built as a BCA data analytics mini-project using Python and pandas.

**Live app:** https://covid-dashboard-nthanusha45.streamlit.app

## Features

- **🌍 Overview** — global totals (countries tracked, total cases, total deaths) and a Top 10 countries by deaths-per-million bar chart
- **📈 Trends** — case trends over time for any set of countries you pick
- **🧮 Compare Countries** — side-by-side case/death comparison between any two countries
- **🛡️ Safety Tips** — mask, sanitation, and social distancing guidance with an awareness poster

## Tech Stack

- [Streamlit](https://streamlit.io/) — web app framework
- [pandas](https://pandas.pydata.org/) / [NumPy](https://numpy.org/) — data processing
- [Plotly Express](https://plotly.com/python/plotly-express/) — interactive charts
- Data source: [Our World in Data — COVID-19 dataset](https://github.com/owid/covid-19-data)

## Project Structure

```
covid_dashboard/
├── app.py               # Main Streamlit app
├── download_data.py     # Manual dataset downloader (optional; app.py auto-downloads if missing)
├── requirements.txt     # Python dependencies
├── .gitignore           # Excludes the large dataset from git
└── images/
    └── banner.png        # Dashboard banner image
```

Note: the `data/` folder (containing the ~90MB dataset CSV) is intentionally excluded from this repo via `.gitignore`. `app.py` downloads it automatically on first run if it isn't present, so no manual step is required for deployment.

## Running Locally

1. Clone this repository:
   ```
   git clone https://github.com/nthanusha45-learn/covid-dashboard.git
   cd covid-dashboard
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. (Optional) Pre-download the dataset — otherwise `app.py` does this automatically on first run:
   ```
   python download_data.py
   ```
4. Run the app:
   ```
   streamlit run app.py
   ```
5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Data Limitations

The Our World in Data COVID-19 dataset stopped receiving daily updates in mid-2024, so figures reflect the data as of that point rather than real-time numbers.

## Author

Thanusha N — BCA Data Analytics Mini-Project