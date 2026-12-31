# Quotes & Author Details Web Scraper

A Python script that scrapes quotes and full author details from multiple pages of `quotes.toscrape.com` and saves everything into a clean, Excel-ready CSV file.

## What this script does
- Scrapes all pages automatically (pagination)
- Opens each author's detail page to get Date of Birth, Birth Location, and Biography
- Cleans line breaks and extra spaces so every record stays in one clean row
- Handles errors with `try/except` so the script keeps running even if a single link fails
- Exports 100 quotes into a UTF-8 CSV file (`quotes_with_authors.csv`)

## Files included
- `quotes_detail_scraper.py` – Python scraping script
- `quotes_with_authors.csv` – Cleaned dataset (100 rows)
- `preview.png` – Screenshot of the output in Excel

## Output Preview
![CSV Preview](preview.png)