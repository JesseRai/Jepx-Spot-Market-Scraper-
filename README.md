# JEPX Spot Market Data Scraper

This Python script uses Selenium to automate the download of daily spot market data from the [Japan Electric Power Exchange (JEPX)](https://www.jepx.jp/electricpower/market-data/spot/), and saves it as a cleaned `.csv` file with Japanese headers.

## Features

- Automates interaction with the modal download interface on the JEPX website
- Waits for download and detects the most recent `.csv`, `.xls`, or `.xlsx` file
- Reads the downloaded file with appropriate encoding
- Saves it in UTF-8 encoded `.csv` format

## Output

The output file is saved in the current working directory as:

```bash
jepx_cleaned.csv
