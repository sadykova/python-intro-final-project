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
