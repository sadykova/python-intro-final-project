# Tolkien Book Finder

Tolkien Book Finder is a simple Python program that allows users to explore J.R.R. Tolkien's books by searching for titles or filtering by publication year.

## API

This project uses the Open Library (https://openlibrary.org/search.json?author=tolkien) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```
Tolkien Book Finder is a simple Python program that allows users to explore J.R.R. Tolkien's books. It gets book information from the Open Library API and processes the data to keep only the details needed for searching by title or publication year.

## CLI Interactions

When the program starts, users are greeted with a menu offering three options:

**1.Search by publication year**: Enter a year to see all of Tolkien's books published that year.

**2.Search by title**: Enter a full or partial title to find matching books.

**3.Exit**: Select this option to close the program.

Users can search by just part of a title, so they don't have to remember the exact book name to find what they're looking for.

## Data Cleaning Decisions -- Option B (Data Engineering)

In this part of the project, I focused on understanding and cleaning the raw data retrieved from the Open Library API. After fetching the data, I inspected the available fields to see what data types they used, how many values were missing, and how many were explicitly set to None. I found that the two fields used for user interaction, title and first_publish_year, were already stored as strings and integers, respectively, so there was no need for explicit type conversion. When it comes to missing data in these two variables I excluded observations that have N/A and only kept complete observations.

Although the program currently uses only these two fields, I wanted to make sure it would be easy to expand in the future. I therefore also looked at all the available field names and created a way to export the full dataset to a CSV file for further inspection and potential use in future features. One interesting thing I noticed was that some fields, such as series_position, series_key, and series_name, appeared only in certain book records. This makes sense because not all books are part of a series. I made sure these fields were included in the data export so I can potentially use them to add more functionality to the program later.

## Loom Link
<a href="https://www.loom.com/share/fa1da62d6b28474390b4afcd83a5335d">Demo Video</a>