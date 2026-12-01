# Property Finder Egypt – Real Estate Web Scraper

A Python web scraping project built to collect real estate property listings from Property Finder Egypt.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- CSV

## Target Website
https://www.propertyfinder.eg/en/buy/properties-for-sale.html

## Extracted Data
The scraper collects the following information from property listings:

- Property Description
- Property Price
- Property Area
- Number of Bedrooms
- Number of Bathrooms
- Property Location
- Property Type
- Advertiser Name
- Property Listing URL
- Property Image URL

## Features
- Scrapes property listings across multiple pages.
- Uses Requests to retrieve webpage HTML.
- Uses BeautifulSoup to parse HTML and extract property information.
- Handles missing information using try/except.
- Stores extracted data in Python dictionaries.
- Collects all listings in a list.
- Exports the results to a CSV file.

## Output
The extracted data is saved in:

`all ads.csv`

The CSV file can be opened using Microsoft Excel or other spreadsheet applications.

## Project Purpose
This project demonstrates practical web scraping skills using Python, Requests, and BeautifulSoup to extract and organize real estate listing data from a real-world website.
