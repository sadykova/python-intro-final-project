import requests

API_URL = "https://openlibrary.org/search.json?author=tolkien"  # Replace with your chosen API endpoint

def fetch_data():
   """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
   try:
       response = requests.get(API_URL)
       response.raise_for_status()
       return response.json()
   except requests.exceptions.RequestException as e:
       print(f"Error: could not fetch data. {e}")
       return []



def process_data(data):
   """Extract and transform the fields you need. Returns a list of dictionaries."""
   cleaned_books = []

   for book in data:
       cleaned_book = {
           "title": book.get("title", "N/A"),
           "first_publish_year": book.get("first_publish_year", "N/A")
       }
       cleaned_books.append(cleaned_book)
   return cleaned_books



def display_results(results):
    """Print results to the terminal in a readable format."""
    print(f"\n{'Title':<60} {'Publication year':<20}")
    print("-" * 90)
    sorted_by_year = sorted(results, key=lambda c: (
                            c.get("first_publish_year")=="N/A",
                            c.get("first_publish_year") if isinstance(c.get("first_publish_year"),int) else 0), reverse=False)
    for c in sorted_by_year[:10]:
        print(f"{c['title']:<60} {c.get('first_publish_year', 'N/A'):<20}")



def main():
    raw = fetch_data()
    data = raw["docs"]

    if not data:
        return
    
    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()


