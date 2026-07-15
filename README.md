# ZIP Downloader

## Project Description

This project downloads ZIP files from a given URL using the Python `requests` library.

It also includes a program to download all 12 monthly ZIP files for the year 2010 from the BTS (Bureau of Transportation Statistics) dataset.

## Files

- download_zip.py → Downloads one ZIP file.
- download_12_months.py → Downloads all 12 monthly ZIP files.
- requirements.txt → Contains the required Python package.

## Requirements

- Python 3
- requests

Install the package:

```bash
pip install -r requirements.txt
```

## Run

Download one ZIP file:

```bash
python download_zip.py
```

Download all 12 ZIP files:

```bash
python download_12_months.py
```

## Output

The downloaded ZIP files will be saved in the current project folder.
