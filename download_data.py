"""Run this once to download the COVID-19 dataset before running the dashboard."""
import urllib.request
import os

os.makedirs("data", exist_ok=True)
url = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"
dest = "data/owid-covid-data.csv"
print("Downloading dataset...")
urllib.request.urlretrieve(url, dest)
print(f"Saved to {dest}")
